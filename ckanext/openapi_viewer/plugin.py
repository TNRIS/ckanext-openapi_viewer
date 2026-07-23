import ckan.plugins as plugins
import ckan.plugins.toolkit as toolkit

import logging

log = logging.getLogger(__name__)

class OpenapiViewerPlugin(plugins.SingletonPlugin):
    plugins.implements(plugins.IConfigurer)
    plugins.implements(plugins.IConfigurable, inherit=True)
    plugins.implements(plugins.IResourceView, inherit=True)
    plugins.implements(plugins.IResourceController, inherit=True)

    # IConfigurer

    def update_config(self, config_):
        toolkit.add_template_directory(config_, 'templates')
        toolkit.add_public_directory(config_, 'public')
        toolkit.add_resource('assets', 'ckanext-openapi_viewer')
        
    
    def info(self):
        return {
            'name': 'openapi_viewer',
            'title': 'OpenAPI Viewer',
            'icon': 'file',
            'default_title': 'OpenAPI Viewer'
        }

    def can_view(self, data_dict):
        res = data_dict["resource"]
        is_openapi = res.get("is_openapi") 
        is_api_fmt = res.get('format', '') == "OPENAPI"
        return is_openapi or is_api_fmt
    
    def view_template(self, context, data_dict):
        return 'openapi_viewer.html'

     # --- IResourceController hooks ---
    def after_resource_create(self, context, resource):
        if resource.get("is_openapi"):
            resource["format"] = "OPENAPI"    

    def after_resource_update(self, context, resource):
        log.info(resource)
        if resource.get("is_openapi"):
            resource["format"] = "OPENAPI"
