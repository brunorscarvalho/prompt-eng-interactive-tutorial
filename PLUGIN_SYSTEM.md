# Plugin System Documentation

## Overview

The Prompt Engineering Interactive Tutorial now includes a comprehensive plugin system that allows you to extend functionality by installing plugins from various marketplaces. This system is designed to be simple, flexible, and compatible with existing plugin ecosystems.

## Features

- **Marketplace Management**: Add and manage multiple plugin marketplaces
- **Plugin Installation**: Install plugins with a single command
- **Manifest Support**: Full support for `.claude-plugin/marketplace.json` manifests
- **Skill Collections**: Install entire collections of skills at once
- **Version Tracking**: Track installation dates and sources for all plugins
- **Easy Uninstallation**: Remove plugins when no longer needed

## Installation

The plugin system is already set up in this repository. No additional installation is required.

## Quick Start

### Add a Marketplace

```bash
./plugin marketplace add coreyhaines31/marketingskills
```

### Install a Plugin

```bash
./plugin install marketing-skills
```

### List Installed Plugins

```bash
./plugin list
```

## Available Commands

### Marketplace Commands

#### Add a Marketplace

Add a new plugin marketplace to your configuration:

```bash
./plugin marketplace add <owner/repo>
```

Examples:
```bash
# GitHub repository format
./plugin marketplace add coreyhaines31/marketingskills

# Full URL format
./plugin marketplace add https://github.com/coreyhaines31/marketingskills
```

#### List Marketplaces

View all configured marketplaces:

```bash
./plugin marketplace list
```

Output example:
```
Configured marketplaces:
  • coreyhaines31/marketingskills
    URL: https://github.com/coreyhaines31/marketingskills
    Added: 2026-02-15T07:04:22.123456
```

#### Remove a Marketplace

Remove a marketplace from your configuration:

```bash
./plugin marketplace remove <marketplace-id>
```

Example:
```bash
./plugin marketplace remove coreyhaines31/marketingskills
```

### Plugin Commands

#### Install a Plugin

Install a plugin from any configured marketplace:

```bash
./plugin install <plugin-name>
```

Examples:
```bash
# Install from any marketplace
./plugin install marketing-skills

# Install from a specific marketplace
./plugin install marketing-skills -m coreyhaines31/marketingskills
```

The installation process will:
1. Check if the plugin is already installed
2. Search configured marketplaces for the plugin
3. Download/update the marketplace repository
4. Install the plugin (or collection of skills)
5. Run any post-installation scripts
6. Record the installation in your config

#### List Installed Plugins

View all currently installed plugins:

```bash
./plugin list
```

Output example:
```
Installed plugins:
  • marketing-skills
    Marketplace: coreyhaines31/marketingskills
    Installed: 2026-02-15T07:07:16.653059
    Path: /home/user/prompt-eng-interactive-tutorial/plugins/installed/marketing-skills
```

#### Uninstall a Plugin

Remove an installed plugin:

```bash
./plugin uninstall <plugin-name>
```

Example:
```bash
./plugin uninstall marketing-skills
```

## Plugin Types

The system supports two types of plugin installations:

### 1. Manifest-Based Plugins

Plugins defined in a `.claude-plugin/marketplace.json` file. These plugins can include multiple skills or components.

Example manifest structure:
```json
{
  "plugins": [
    {
      "name": "marketing-skills",
      "description": "Collection of marketing skills",
      "skills": [
        "./skills/copywriting",
        "./skills/seo-audit",
        "./skills/page-cro"
      ]
    }
  ]
}
```

When you install a manifest-based plugin, all listed skills are installed together.

### 2. Directory-Based Plugins

Simple plugins that are just directories in the marketplace repository. The system will search common locations:
- `<plugin-name>/`
- `plugins/<plugin-name>/`
- `skills/<plugin-name>/`

## Directory Structure

```
plugins/
├── .config/                    # Configuration files
│   ├── marketplaces.json      # Marketplace registry
│   └── installed.json         # Installed plugins registry
├── cache/                      # Cached marketplace repositories
│   └── coreyhaines31_marketingskills/
├── installed/                  # Installed plugins
│   └── marketing-skills/
│       ├── copywriting/
│       ├── seo-audit/
│       └── ...
├── plugin_manager.py          # Core plugin manager
└── ...
```

## Configuration Files

### marketplaces.json

Stores all configured marketplaces:

```json
{
  "coreyhaines31/marketingskills": {
    "url": "https://github.com/coreyhaines31/marketingskills",
    "owner": "coreyhaines31",
    "repo": "marketingskills",
    "added_at": "2026-02-15T07:04:22.123456"
  }
}
```

### installed.json

Tracks all installed plugins:

```json
{
  "marketing-skills": {
    "marketplace": "coreyhaines31/marketingskills",
    "installed_at": "2026-02-15T07:07:16.653059",
    "path": "/home/user/prompt-eng-interactive-tutorial/plugins/installed/marketing-skills",
    "type": "manifest"
  }
}
```

## Example: Marketing Skills Installation

The marketing skills collection is a perfect example of the plugin system in action:

1. **Add the marketplace:**
   ```bash
   ./plugin marketplace add coreyhaines31/marketingskills
   ```

2. **Install all marketing skills:**
   ```bash
   ./plugin install marketing-skills
   ```

   This installs 25 marketing skills including:
   - Conversion optimization (page-cro, signup-flow-cro, etc.)
   - Content & copy (copywriting, copy-editing, email-sequence)
   - SEO & discovery (seo-audit, programmatic-seo, schema-markup)
   - Strategy & monetization (pricing-strategy, marketing-ideas)
   - And many more!

3. **Verify installation:**
   ```bash
   ./plugin list
   ls plugins/installed/marketing-skills/
   ```

## Creating Your Own Marketplace

To create your own plugin marketplace:

1. Create a GitHub repository
2. Add a `.claude-plugin/marketplace.json` file:
   ```json
   {
     "name": "my-marketplace",
     "plugins": [
       {
         "name": "my-plugin",
         "description": "My awesome plugin",
         "skills": [
           "./skills/my-skill"
         ]
       }
     ]
   }
   ```
3. Add your plugins/skills in the appropriate directories
4. Users can add your marketplace: `./plugin marketplace add yourname/yourrepo`

## Troubleshooting

### Plugin Not Found

If you get "Plugin not found in any marketplace":
- Verify the marketplace is added: `./plugin marketplace list`
- Check the marketplace repository has the plugin
- Ensure the plugin name matches exactly

### Installation Fails

If installation fails:
- Check your internet connection (marketplaces are cloned via git)
- Ensure git is installed and configured
- Check permissions on the plugins directory
- Review the error message for specific details

### Already Installed Warning

If you see "Plugin is already installed":
- Uninstall first: `./plugin uninstall <name>`
- Then reinstall: `./plugin install <name>`

## Advanced Usage

### Custom Plugin Directory

You can initialize the plugin manager with a custom directory:

```python
from plugins.plugin_manager import PluginManager

manager = PluginManager(base_dir='/custom/path')
```

### Post-Install Scripts

Plugins can include a `post-install.sh` script that runs after installation. This is useful for:
- Setting up dependencies
- Creating configuration files
- Running initial setup tasks

## Support

For issues, questions, or contributions:
- Check existing issues in the repository
- Create a new issue with detailed information
- Contribute improvements via pull requests

## License

The plugin system is part of the Prompt Engineering Interactive Tutorial and follows the same license as the main project.
