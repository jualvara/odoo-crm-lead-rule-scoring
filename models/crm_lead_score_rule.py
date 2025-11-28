# -*- coding: utf-8 -*-

from odoo import api, fields, models


class CrmLeadScoreRule(models.Model):
    _name = "crm.lead.score.rule"
    _description = "Regla de Lead Scoring"

    name = fields.Char(string="Nombre", required=True)
    active = fields.Boolean(string="Activo", default=True)
    weight = fields.Integer(string="Puntos", required=True, help="Puntuación que aporta esta regla.")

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

    # Condiciones comunes
    source_id = fields.Many2one("utm.source", string="Fuente del Lead")
    country_id = fields.Many2one("res.country", string="País")
    industry_id = fields.Many2one("res.partner.industry", string="Industria")

    min_expected_revenue = fields.Float(string="Importe estimado mínimo")
    max_expected_revenue = fields.Float(string="Importe estimado máximo")

    team_ids = fields.Many2many("crm.team", string="Equipos de Ventas")
    stage_ids = fields.Many2many("crm.stage", string="Etapas de CRM")

    @api.model
    def _applies_to_lead(self, rule, lead):
        """Devuelve True si la regla aplica al lead dado."""
        # Tipo (lead / opportunity)
        if rule.apply_on == "lead" and lead.type != "lead":
            return False
        if rule.apply_on == "opportunity" and lead.type != "opportunity":
            return False

        # Equipos de ventas
        if rule.team_ids and lead.team_id not in rule.team_ids:
            return False

        # Etapas
        if rule.stage_ids and lead.stage_id not in rule.stage_ids:
            return False

        # Fuente
        if rule.source_id and lead.source_id != rule.source_id:
            return False

        # País (desde partner o directamente en el lead si existe country_id)
        lead_country = lead.country_id or lead.partner_id.country_id
        if rule.country_id and lead_country != rule.country_id:
            return False

        # Industria (del partner)
        if rule.industry_id and lead.partner_id.industry_id != rule.industry_id:
            return False

        # Importe estimado
        if rule.min_expected_revenue and lead.expected_revenue < rule.min_expected_revenue:
            return False
        if rule.max_expected_revenue and lead.expected_revenue > rule.max_expected_revenue:
            return False

        return True

    @api.model
    def compute_score_for_lead(self, lead):
        """Calcula el score del lead a partir de todas las reglas activas."""
        score = 0
        rules = self.search([("active", "=", True)])
        for rule in rules:
            if self._applies_to_lead(rule, lead):
                score += rule.weight
        return score