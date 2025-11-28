# -*- coding: utf-8 -*-

from odoo import api, fields, models


class CrmLead(models.Model):
    _inherit = "crm.lead"

    score_rule = fields.Integer(string="Lead Score (Reglas)", readonly=True)
    score_segment = fields.Selection(
        [
            ("low", "Bajo"),
            ("medium", "Medio"),
            ("high", "Alto"),
        ],
        string="Segmento de Score",
        readonly=True,
    )

    def _compute_score_segment_from_score(self):
        """Asigna segmento según el score. Rango simple, ajustable si quieres."""
        for lead in self:
            if lead.score_rule >= 70:
                lead.score_segment = "high"
            elif lead.score_rule >= 40:
                lead.score_segment = "medium"
            else:
                lead.score_segment = "low"

    def _recalculate_score(self):
        """Recalcula el score para los leads y ejecuta acciones."""
        Rule = self.env["crm.lead.score.rule"]
        Action = self.env["crm.lead.score.action"]
        actions = Action.search([("active", "=", True)])

        for lead in self:
            old_score = lead.score_rule
            new_score = Rule.compute_score_for_lead(lead)
            lead.score_rule = new_score
            lead._compute_score_segment_from_score()

            # Ejecutar acciones según cambios de score
            for action in actions:
                action.run_actions_for_lead(lead, old_score, new_score)

    def action_recalculate_score(self):
        """Acción de botón para recalcular el score de los leads seleccionados."""
        self._recalculate_score()

    @api.model
    def cron_recalculate_scores(self):
        """Método llamado por cron para recalcular scores periódicamente."""
        domain = [("active", "=", True)]
        leads = self.search(domain)
        leads._recalculate_score()