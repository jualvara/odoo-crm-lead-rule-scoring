# -*- coding: utf-8 -*-
{
    "name": "CRM Lead Rule Scoring",
    "summary": "Lead scoring configurable por reglas, con acciones automáticas por cambios de score.",
    "version": "18.0.1.0.0",
    "author": "jualvara",
    "license": "AGPL-3",
    "website": "https://github.com/jualvara/odoo-crm-lead-rule-scoring",
    "category": "Sales/CRM",
    "depends": ["crm", "mail"],
    "data": [
        "security/security_groups.xml",
        "security/ir.model.access.csv",
        "data/ir_cron_data.xml",
        "views/crm_lead_score_rule_views.xml",
        "views/crm_lead_score_action_views.xml",
        "views/crm_lead_views.xml",
        "views/res_config_settings_views.xml",
    ],
    "installable": True,
    "application": False,
}