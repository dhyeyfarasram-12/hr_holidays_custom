# -*- coding: utf-8 -*-
from odoo import api, fields, models


class HrLeaveAllocation(models.Model):
    _inherit = 'hr.leave.allocation'

    job_id = fields.Many2one(
        'hr.job', string='Job Position',
        related='employee_id.job_id', store=True, readonly=True)

    utilization_rate = fields.Float(
        string='Utilization Rate', compute='_compute_utilization_rate',
        digits=(5, 2),
        help="Percentage of allocated time off that has been taken (Taken Days / Allocated Days).")

    @api.depends('number_of_days', 'leaves_taken')
    def _compute_utilization_rate(self):
        for allocation in self:
            if allocation.number_of_days:
                allocation.utilization_rate = allocation.leaves_taken / allocation.number_of_days
            else:
                allocation.utilization_rate = 0.0