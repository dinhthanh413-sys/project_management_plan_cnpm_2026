from odoo import fields, models


class ErpSignBootstrap(models.Model):
    _name = "erp.sign.bootstrap"
    _description = "ERP Sign Technical Bootstrap"
    _order = "id desc"

    name = fields.Char(
        string="Reference",
        required=True,
    )

    description = fields.Text(
        string="Description",
    )
