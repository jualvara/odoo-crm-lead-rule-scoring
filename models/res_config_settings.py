# -*- coding: utf-8 -*-

from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    scoring_cron_enabled = fields.Boolean(
        string="Recalcular scores automáticamente",
        help="Si está activo, un cron recalculará periódicamente el score de todos los leads activos.",
        default=True,
    )
    map_box_token = fields.Char(
        string="Token MapBox",
        help="Token necesario para las vistas de mapa heredadas.",
        config_parameter="web_map.map_box_token",
    )

    @api.model
    def get_values(self):
        res = super().get_values()
        IrConfig = self.env["ir.config_parameter"].sudo()
        res.update(
            scoring_cron_enabled=IrConfig.get_param(
                "crm_lead_rule_scoring.scoring_cron_enabled", "True"
            )
            == "True",
        )
        return res

    def set_values(self):
        super().set_values()
        IrConfig = self.env["ir.config_parameter"].sudo()
        IrConfig.set_param(
            "crm_lead_rule_scoring.scoring_cron_enabled",
            "True" if self.scoring_cron_enabled else "False",
        )
