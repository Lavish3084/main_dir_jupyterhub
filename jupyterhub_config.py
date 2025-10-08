

c = get_config()  #noqa
c.JupyterHub.spawner_class = "simple" 
c.JupyterHub.admin_access =True
c.JupyterHub.bind_url = "http://0.0.0.0:1209"  # listen on all IPs
#c.JupyterHub.external_url = "https://testhub.cuai.space/hub"
#c.JupyterHub.trust_xheaders = True
# In jupyterhub_config.py
c.JupyterHub.template_paths = ['/workspace/jupyterhub/share/jupyterhub/templates']



# Allow cross-origin requests (optional for testing)
#c.JupyterHub.allow_origin = "*" 
c.JupyterHub.services = [
    {
        "name": "nvidia-smi",
        "url": "http://127.0.0.1:8888",
        "command": ["python3", "/workspace/jupyterhub/nvidia_service.py"],
        "admin": True,
    }
]

c.Spawner.default_url = '/lab'
c.Spawner.notebook_dir = '/workspace/users/{username}'
from nativeauthenticator import NativeAuthenticator


c.JupyterHub.authenticator_class = NativeAuthenticator
c.NativeAuthenticator.open_signup = True

c.NativeAuthenticator.confirm_signups = True
c.JupyterHub.template_paths = [
    "/workspace/jupyterhub/templates/html"
]
c.Authenticator.allowed_users = {"Lavish", "Admin", "tbi"}
c.Authenticator.admin_users = {"Admin","tbi"}

# c.JupyterHub.authenticator_class = 'oauthenticator.github.GitHubOAuthenticator'
# c.GitHubOAuthenticator.client_id = ' Ov23li29o7yO2LEyxnx8 '
# c.GitHubOAuthenticator.client_secret = '67cca9a4b534f0dd6fbb67d04249cb94dfeaff9e'
# c.GitHubOAuthenticator.oauth_callback_url = 'https://testhub.cuai.space/hub/oauth_callback'
# c.GitHubOAuthenticator.scope = ['read:user', 'repo']  # 'repo' scope needed for private repos

