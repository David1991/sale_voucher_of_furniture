# -*- coding: utf-8 -*-
# from odoo import http


# class Furniture(http.Controller):
#     @http.route('/furniture/furniture', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/furniture/furniture/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('furniture.listing', {
#             'root': '/furniture/furniture',
#             'objects': http.request.env['furniture.furniture'].search([]),
#         })

#     @http.route('/furniture/furniture/objects/<model("furniture.furniture"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('furniture.object', {
#             'object': obj
#         })

