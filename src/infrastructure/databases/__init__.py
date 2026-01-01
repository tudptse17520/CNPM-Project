# ------------------------------------------------------ PostgreSQl -------------------------------------------------------

# Import hàm init PostgreSQL
from infrastructure.databases.postgresql import init_postgresql

# Import toàn bộ models để SQLAlchemy load metadata
from infrastructure.models import *

def init_db(app):
    """
    Hàm khởi tạo database – được gọi khi Flask start
    """
    init_postgresql(app)

# Export Base cho các nơi khác dùng
from infrastructure.databases.base import Base






# --------------------------------------------------- SqlServer -------------------------------------------------
# from infrastructure.databases.mssql import init_mssql
# from infrastructure.models import course_register_model, todo_model, user_model, course_model, consultant_model, appointment_model, program_model, feedback_model,survey_model

# def init_db(app):
#     init_mssql(app)
    
# from infrastructure.databases.mssql import Base