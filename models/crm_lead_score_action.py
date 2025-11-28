# -*- coding: utf-8 -*-

from datetime import timedelta

from odoo import api, fields, models


class CrmLeadScoreAction(models.Model):
    _name = "crm.lead.score.action"
    _description = "Acción basada en Score de Lead"

    name = fields.Char(string="Nombre", required=True)
    active = fields.Boolean(string="Activo", default=True)

    trigger_type = fields.Selection(
        [
            ("on_enter_range", "Al entrar en rango"),
            ("on_score_increase", "Al aumentar X puntos"),
            ("on_score_decrease", "Al disminuir X puntos"),
        ],
        string="Tipo de disparador",
        required=True,
        default="on_enter_range",
    )

    min_score = fields.Integer(string="Score mínimo")
    max_score = fields.Integer(string="Score máximo")
    delta_score = fields.Integer(
        string="Variación mínima de score",
        help="Número mínimo de puntos que debe subir o bajar el score.",
    )

    # Segmentación
    apply_on = fields.Selection(
        [
            ("lead", "Leads"),
            ("opportunity", "Oportunidades"),
            ("both", "Leads y Oportunidades"),
        ],
        string="Aplicar en",
        default="both",
        required=True,
    )
    team_ids = fields.Many2many("crm.team", string="Equipos de Ventas")
    stage_ids = fields.Many2many("crm.stage", string="Etapas de CRM")
    company_ids = fields.Many2many("res.company", string="Compañías")

    # Acciones
    assign_team_id = fields.Many2one("crm.team", string="Asignar a equipo")
    assign_user_id = fields.Many2one("res.users", string="Asignar a usuario")

    create_activity = fields.Boolean(string="Crear actividad")
    activity_type_id = fields.Many2one("mail.activity.type", string="Tipo de actividad")
    activity_summary = fields.Char(string="Resumen de la actividad")
    activity_deadline_days = fields.Integer(
        string="Días para vencimiento",
        default=1,
        help="Número de días a partir de hoy para la fecha límite de la actividad.",
    )

    send_email = fields.Boolean(string="Enviar email")
    mail_template_id = fields.Many2one("mail.template", string="Plantilla de email")

    @api.model
    def _applies_to_lead(self, action, lead):
        """Comprueba si la acción es aplicable al lead según segmentación."""
        if action.apply_on == "lead" and lead.type != "lead":
            return False
        if action.apply_on == "opportunity" and lead.type != "opportunity":
            return False

        if action.team_ids and lead.team_id not in action.team_ids:
            return False
        if action.stage_ids and lead.stage_id not in action.stage_ids:
            return False
        if action.company_ids and lead.company_id not in action.company_ids:
            return False

        return True

    @api.model
    def _check_trigger(self, action, old_score, new_score):
        """Devuelve True si el cambio de score dispara la acción."""
        if action.trigger_type == "on_enter_range":
            if action.min_score or action.max_score:
                in_old = (
                    (not action.min_score or old_score >= action.min_score)
                    and (not action.max_score or old_score <= action.max_score)
                )
                in_new = (
                    (not action.min_score or new_score >= action.min_score)
                    and (not action.max_score or new_score <= action.max_score)
                )
                # Disparar sólo cuando entra al rango
                return (not in_old) and in_new
            return False

        if action.trigger_type == "on_score_increase":
            if action.delta_score:
                diff = new_score - old_score
                return diff >= action.delta_score
            return False

        if action.trigger_type == "on_score_decrease":
            if action.delta_score:
                diff = old_score - new_score
                return diff >= action.delta_score
            return False

        return False

    def run_actions_for_lead(self, lead, old_score, new_score):
        """Evalúa y ejecuta las acciones sobre un lead dado el cambio de score."""
        self.ensure_one()
        action = self

        if not action._applies_to_lead(action, lead):
            return

        if not action._check_trigger(action, old_score, new_score):
            return

        # Asignación de equipo/usuario
        if action.assign_team_id:
            lead.team_id = action.assign_team_id
        if action.assign_user_id:
            lead.user_id = action.assign_user_id

        # Crear actividad
        if action.create_activity and action.activity_type_id:
            deadline = fields.Date.today()
            if action.activity_deadline_days:
                deadline = fields.Date.today() + timedelta(days=action.activity_deadline_days)

            lead.activity_schedule(
                activity_type_id=action.activity_type_id.id,
                summary=action.activity_summary or action.name,
                date_deadline=deadline,
            )

        # Enviar email
        if action.send_email and action.mail_template_id:
            action.mail_template_id.send_mail(lead.id, force_send=True)