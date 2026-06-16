from odoo import http
from odoo.http import request
from odoo.addons.website.controllers.main import Website

class Main(http.Controller):
    @http.route('/my_hostel/students', type='http', auth='none')
    def students(self):
        students=request.env['hostel.student'].sudo().search([])
        html_result='<html><body><ul>'
        for student in students:
            html_result += '<li>%s</li>' % student.name
        html_result += '</ul></body></html>'
        return html_result
    @http.route('/my_hostel/students/json', type='json', auth='json')
    def students_json(self):
        records=request.env['hostel.student'].sudo().search([])
        return records.read(['name'])

    @http.route('/my_hostel/all-students', type='http', auth='none')
    def all_students(self):
        students = request.env['hostel.student'].sudo().search([])
        html_result = '<html><body><ul>'
        for student in students:
            html_result += "<li> %s </li>" % student.name
        html_result += '</ul></body></html>'
        return html_result

    # Route 3 — auth='public'
    @http.route('/my_hostel/all-students/mark-mine', type='http', auth='public')
    def all_students_mark_mine(self):
        students = request.env['hostel.student'].sudo().search([])
        my_students = request.env['hostel.student'].sudo().search([
            ('create_uid', '=', request.env.user.id)
        ])
        html_result = '<html><body><ul>'
        for student in students:
            if student.id in my_students.ids:
                html_result += "<li><b> %s </b></li>" % student.name
            else:
                html_result += "<li> %s </li>" % student.name
        html_result += '</ul></body></html>'
        return html_result

    # Route 4 — auth='user'
    @http.route('/my_hostel/all-students/mine', type='http', auth='user')
    def all_students_mine(self):
        students = request.env['hostel.student'].sudo().search([
            ('create_uid', '=', request.env.user.id)
        ])
        html_result = '<html><body><ul>'
        for student in students:
            html_result += "<li> %s </li>" % student.name
        html_result += '</ul></body></html>'
        return html_result

    # JSON Route
    @http.route('/my_hostel/students/json', type='json', auth='none')
    def students_json(self):
        records = request.env['hostel.student'].sudo().search([])
        return records.read(['name'])

    # Route 5 — Traditional Parameter
    @http.route('/my_hostel/student_details', type='http', auth='none')
    def student_details(self, student_id):
        record = request.env['hostel.student'].sudo().browse(int(student_id))
        return u'<html><body><h1>%s</h1>Room No: %s' % (
            record.name, str(record.room_id.room_no) or 'none')

    # Route 6 — Path mein Parameter
    @http.route("/my_hostel/student_details/<model('hostel.student'):student>",
                type='http', auth='none')
    def student_details_in_path(self, student):
        return self.student_details(student.id)

    @http.route('/demo_page', type='http', auth='none')
    def demo_page(self):
        image_url = '/my_hostel/static/src/odoo.png'
        html_result = """<html>
        <body>
            <img src="%s"/>
        </body>
        </html>""" % image_url
        return html_result

class WebsiteInfo(Website):
        @http.route()
        def website_info(self):
            result = super(WebsiteInfo, self).website_info()
            result.qcontext['apps'] = result.qcontext['apps'].filtered(
                lambda x: x.name != 'website'
            )
            return result
