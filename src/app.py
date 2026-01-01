from flask import Flask, jsonify
from flasgger import Swagger
from flask_swagger_ui import get_swaggerui_blueprint

from config import Config, SwaggerConfig
from infrastructure.databases import init_db
from api.middleware import middleware
from api.swagger import spec


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # =====================
    # Swagger Spec
    # =====================
    Swagger(
        app,
        template=SwaggerConfig.template,
        config=SwaggerConfig.swagger_config
    )

    # =====================
    # Swagger UI
    # =====================
    SWAGGER_URL = '/docs'
    API_URL = '/apispec.json'

    swaggerui_blueprint = get_swaggerui_blueprint(
        SWAGGER_URL,
        API_URL,
        config={'app_name': "Scan To Order (S2O) API"}
    )
    app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

    # =====================
    # Database
    # =====================
    init_db(app)

    # =====================
    # Middleware
    # =====================
    middleware(app)

    # =====================
    # Swagger JSON
    # =====================
    @app.route("/swagger.json")
    def swagger_json():
        return jsonify(spec.to_dict())

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=9999, debug=True)






# from flask import Flask, jsonify
# from api.swagger import spec
# from api.controllers.todo_controller import bp as todo_bp
# from api.middleware import middleware
# from api.responses import success_response
# from infrastructure.databases import init_db
# from config import Config
# from flasgger import Swagger
# from config import SwaggerConfig
# from flask_swagger_ui import get_swaggerui_blueprint


# def create_app():
#     app = Flask(__name__)
#     Swagger(app)
#     # Đăng ký blueprint trước
#     app.register_blueprint(todo_bp)

#      # Thêm Swagger UI blueprint
#     SWAGGER_URL = '/docs'
#     API_URL = '/swagger.json'
#     swaggerui_blueprint = get_swaggerui_blueprint(
#         SWAGGER_URL,
#         API_URL,
#         config={'app_name': "Todo API"}
#     )
#     app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

#     try:
#         init_db(app)
#     except Exception as e:
#         print(f"Error initializing database: {e}")

#     # Register middleware
#     middleware(app)

#     # Register routes
#     with app.test_request_context():
#         for rule in app.url_map.iter_rules():
#             # Thêm các endpoint khác nếu cần
#             if rule.endpoint.startswith(('todo.', 'course.', 'user.')):
#                 view_func = app.view_functions[rule.endpoint]
#                 print(f"Adding path: {rule.rule} -> {view_func}")
#                 spec.path(view=view_func)

#     @app.route("/swagger.json")
#     def swagger_json():
#         return jsonify(spec.to_dict())

#     return app
# # Run the application

# if __name__ == '__main__':
#     app = create_app()
#     app.run(host='0.0.0.0', port=9999, debug=True)