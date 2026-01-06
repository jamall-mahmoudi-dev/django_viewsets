from django import template
import datetime
import re
from  blog.models import Post 

# khali mohem 
register = template.Library()


@register.simple_tag
def salam():
    return 'salam Django'

@register.simple_tag
def multiply(a, b):
    return a * b

@register.inclusion_tag('blog/popular_post.html')
def popular_post():
    posts = Post.objects.filter(status=1).order_by('-name')
    return {'posts':posts}


@register.simple_tag
def current_time(format_string):
    return datetime.datetime.now().strftime(format_string)





# Node-based tag 
class CurrentTimeNode3(template.Node):
    def __init__(self, format_string, var_name):
        self.format_string = format_string
        self.var_name = var_name

    def render(self, context):
        context[self.var_name] = datetime.datetime.now().strftime(self.format_string)
        return ""


def do_current_time(parser, token):
    # This version uses a regular expression to parse tag contents.
    try:
        # Splitting by None == splitting by spaces.
        tag_name, arg = token.contents.split(None, 1)
    except ValueError:
        raise template.TemplateSyntaxError(
            "%r tag requires arguments" % token.contents.split()[0]
        )
        
      # regex pattern  \W+  [A-Za-z-0-9] and  .*?  
    m = re.search(r"(.*?) as (\w+)", arg)
    if not m:
        raise template.TemplateSyntaxError("%r tag had invalid arguments" % tag_name)
    format_string, var_name = m.groups()
    if not (format_string[0] == format_string[-1] and format_string[0] in ('"', "'")):
        raise template.TemplateSyntaxError(
            "%r tag's argument should be in quotes" % tag_name
        )
    return CurrentTimeNode3(format_string[1:-1], var_name)  