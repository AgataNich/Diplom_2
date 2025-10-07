class Url:
    main_site = 'https://stellarburgers.education-services.ru'
    api_base = f'{main_site}/api'
    user_login = f'{api_base}/auth/login'
    logout = f'{api_base}/auth/logout'
    token = f'{api_base}/auth/token'
    create_order = f'{api_base}/orders'
    create_user = f'{api_base}/auth/register'

