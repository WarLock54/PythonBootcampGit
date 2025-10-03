import yaml
from jinja2 import Environment, FileSystemLoader

# Set up the Jinja2 environment to look for templates in the current directory
env = Environment(loader=FileSystemLoader('.'), trim_blocks=True, lstrip_blocks=True)
template = env.get_template('vhosts.j2')

# Load the data from the YAML file
try:
    with open('data.yml', 'r') as file:
        data = yaml.safe_load(file)
except FileNotFoundError:
    print("Error: data.yml not found.")
    exit(1)
except yaml.YAMLError as e:
    print(f"Error parsing YAML file: {e}")
    exit(1)

# Render the template using the loaded data
if 'virtualhosts' in data:
    output_config = template.render(virtualhosts=data['virtualhosts'])
else:
    print("Error: 'virtualhosts' key not found in data.yml")
    exit(1)

# Write the rendered output to the final config file
with open('vhosts.conf', 'w') as file:
    file.write(output_config)

print("Successfully generated vhosts.conf")