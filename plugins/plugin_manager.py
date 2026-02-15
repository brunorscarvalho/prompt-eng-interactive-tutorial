"""
Plugin Manager for Prompt Engineering Interactive Tutorial
Handles plugin installation, marketplace management, and plugin lifecycle.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional
from urllib.parse import urlparse


class PluginManager:
    """Manages plugins, marketplaces, and installations."""

    def __init__(self, base_dir: Optional[str] = None):
        """Initialize the plugin manager.

        Args:
            base_dir: Base directory for plugins. Defaults to ./plugins
        """
        if base_dir is None:
            base_dir = Path(__file__).parent
        self.base_dir = Path(base_dir)
        self.config_dir = self.base_dir / ".config"
        self.installed_dir = self.base_dir / "installed"
        self.cache_dir = self.base_dir / "cache"

        # Ensure directories exist
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.installed_dir.mkdir(parents=True, exist_ok=True)
        self.cache_dir.mkdir(parents=True, exist_ok=True)

        # Config files
        self.marketplaces_file = self.config_dir / "marketplaces.json"
        self.installed_file = self.config_dir / "installed.json"

        # Load config
        self.marketplaces = self._load_marketplaces()
        self.installed = self._load_installed()

    def _load_marketplaces(self) -> Dict:
        """Load marketplace configuration."""
        if self.marketplaces_file.exists():
            with open(self.marketplaces_file, 'r') as f:
                return json.load(f)
        return {}

    def _save_marketplaces(self):
        """Save marketplace configuration."""
        with open(self.marketplaces_file, 'w') as f:
            json.dump(self.marketplaces, f, indent=2)

    def _load_installed(self) -> Dict:
        """Load installed plugins configuration."""
        if self.installed_file.exists():
            with open(self.installed_file, 'r') as f:
                return json.load(f)
        return {}

    def _save_installed(self):
        """Save installed plugins configuration."""
        with open(self.installed_file, 'w') as f:
            json.dump(self.installed, f, indent=2)

    def add_marketplace(self, repo: str) -> Dict:
        """Add a marketplace repository.

        Args:
            repo: Repository in format 'owner/repo' or full URL

        Returns:
            Result dictionary with status and message
        """
        # Parse repository
        if '/' in repo and not repo.startswith('http'):
            # Format: owner/repo
            owner, repo_name = repo.split('/', 1)
            url = f"https://github.com/{owner}/{repo_name}"
        else:
            url = repo
            # Extract owner/repo from URL
            parsed = urlparse(url)
            path_parts = parsed.path.strip('/').split('/')
            if len(path_parts) >= 2:
                owner = path_parts[0]
                repo_name = path_parts[1].replace('.git', '')
            else:
                return {
                    'status': 'error',
                    'message': f'Invalid repository format: {repo}'
                }

        marketplace_id = f"{owner}/{repo_name}"

        # Check if already exists
        if marketplace_id in self.marketplaces:
            return {
                'status': 'warning',
                'message': f'Marketplace {marketplace_id} already exists'
            }

        # Add marketplace
        self.marketplaces[marketplace_id] = {
            'url': url,
            'owner': owner,
            'repo': repo_name,
            'added_at': self._get_timestamp()
        }
        self._save_marketplaces()

        return {
            'status': 'success',
            'message': f'Added marketplace: {marketplace_id}',
            'marketplace': marketplace_id
        }

    def list_marketplaces(self) -> List[Dict]:
        """List all configured marketplaces.

        Returns:
            List of marketplace information
        """
        return [
            {
                'id': market_id,
                **details
            }
            for market_id, details in self.marketplaces.items()
        ]

    def remove_marketplace(self, marketplace_id: str) -> Dict:
        """Remove a marketplace.

        Args:
            marketplace_id: Marketplace ID (owner/repo)

        Returns:
            Result dictionary
        """
        if marketplace_id not in self.marketplaces:
            return {
                'status': 'error',
                'message': f'Marketplace {marketplace_id} not found'
            }

        del self.marketplaces[marketplace_id]
        self._save_marketplaces()

        return {
            'status': 'success',
            'message': f'Removed marketplace: {marketplace_id}'
        }

    def install_plugin(self, plugin_name: str, marketplace_id: Optional[str] = None) -> Dict:
        """Install a plugin from a marketplace.

        Args:
            plugin_name: Name of the plugin to install
            marketplace_id: Optional marketplace ID. If None, searches all marketplaces

        Returns:
            Result dictionary
        """
        # Check if already installed
        if plugin_name in self.installed:
            return {
                'status': 'warning',
                'message': f'Plugin {plugin_name} is already installed'
            }

        # Determine which marketplaces to search
        if marketplace_id:
            if marketplace_id not in self.marketplaces:
                return {
                    'status': 'error',
                    'message': f'Marketplace {marketplace_id} not found'
                }
            marketplaces_to_search = {marketplace_id: self.marketplaces[marketplace_id]}
        else:
            marketplaces_to_search = self.marketplaces

        if not marketplaces_to_search:
            return {
                'status': 'error',
                'message': 'No marketplaces configured. Add a marketplace first.'
            }

        # Try to install from each marketplace
        for market_id, market_info in marketplaces_to_search.items():
            result = self._install_from_marketplace(plugin_name, market_id, market_info)
            if result['status'] == 'success':
                return result

        return {
            'status': 'error',
            'message': f'Plugin {plugin_name} not found in any marketplace'
        }

    def _install_from_marketplace(self, plugin_name: str, marketplace_id: str,
                                   market_info: Dict) -> Dict:
        """Install a plugin from a specific marketplace.

        Args:
            plugin_name: Plugin name
            marketplace_id: Marketplace ID
            market_info: Marketplace information

        Returns:
            Result dictionary
        """
        # Clone or update marketplace cache
        cache_path = self.cache_dir / marketplace_id.replace('/', '_')

        try:
            if not cache_path.exists():
                # Clone the repository
                print(f"Cloning marketplace {marketplace_id}...")
                subprocess.run(
                    ['git', 'clone', market_info['url'], str(cache_path)],
                    check=True,
                    capture_output=True,
                    text=True
                )
            else:
                # Update existing clone
                print(f"Updating marketplace {marketplace_id}...")
                subprocess.run(
                    ['git', '-C', str(cache_path), 'pull'],
                    check=True,
                    capture_output=True,
                    text=True
                )
        except subprocess.CalledProcessError as e:
            return {
                'status': 'error',
                'message': f'Failed to clone/update marketplace: {e.stderr}'
            }

        # Look for plugin in marketplace
        plugin_info = self._find_plugin_in_marketplace(cache_path, plugin_name)
        if not plugin_info:
            return {
                'status': 'error',
                'message': f'Plugin {plugin_name} not found in {marketplace_id}'
            }

        # Install the plugin
        install_path = self.installed_dir / plugin_name
        try:
            if install_path.exists():
                shutil.rmtree(install_path)

            install_path.mkdir(parents=True, exist_ok=True)

            # Handle different plugin types
            if plugin_info['type'] == 'manifest':
                # Manifest-based installation
                manifest = plugin_info['manifest']
                marketplace_path = plugin_info['marketplace_path']

                # Install each skill listed in manifest
                skills = manifest.get('skills', [])
                if not skills:
                    return {
                        'status': 'error',
                        'message': f'Plugin {plugin_name} has no skills defined in manifest'
                    }

                installed_count = 0
                for skill_path in skills:
                    # Resolve skill path relative to marketplace
                    if skill_path.startswith('./'):
                        skill_path = skill_path[2:]

                    source_path = marketplace_path / skill_path
                    if source_path.exists() and source_path.is_dir():
                        dest_path = install_path / source_path.name
                        shutil.copytree(source_path, dest_path)
                        installed_count += 1
                        print(f"  ✓ Installed skill: {source_path.name}")

                print(f"\nInstalled {installed_count} skills")

            elif plugin_info['type'] == 'directory':
                # Directory-based installation
                plugin_path = plugin_info['path']
                # Remove the parent directory we just created and copy the whole thing
                install_path.rmdir()
                shutil.copytree(plugin_path, install_path)

            # Record installation
            self.installed[plugin_name] = {
                'marketplace': marketplace_id,
                'installed_at': self._get_timestamp(),
                'path': str(install_path),
                'type': plugin_info['type']
            }
            self._save_installed()

            # Run post-install if exists
            self._run_post_install(install_path)

            return {
                'status': 'success',
                'message': f'Successfully installed {plugin_name} from {marketplace_id}',
                'plugin': plugin_name,
                'path': str(install_path)
            }
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to install plugin: {str(e)}'
            }

    def _find_plugin_in_marketplace(self, marketplace_path: Path, plugin_name: str) -> Optional[Dict]:
        """Find a plugin in a marketplace repository.

        Args:
            marketplace_path: Path to marketplace repository
            plugin_name: Plugin name to find

        Returns:
            Dictionary with plugin info or None if not found
        """
        # Check for marketplace manifest
        manifest_path = marketplace_path / '.claude-plugin' / 'marketplace.json'
        if manifest_path.exists():
            try:
                with open(manifest_path, 'r') as f:
                    manifest = json.load(f)

                # Look for plugin in manifest
                for plugin in manifest.get('plugins', []):
                    if plugin.get('name') == plugin_name:
                        return {
                            'type': 'manifest',
                            'manifest': plugin,
                            'marketplace_path': marketplace_path
                        }
            except Exception as e:
                print(f"Warning: Failed to parse manifest: {e}")

        # Fallback to directory search
        # Common plugin directory patterns
        patterns = [
            marketplace_path / plugin_name,
            marketplace_path / 'plugins' / plugin_name,
            marketplace_path / 'skills' / plugin_name,
            marketplace_path / f"{plugin_name}-skill",
            marketplace_path / 'skills' / f"{plugin_name}-skill",
        ]

        for pattern in patterns:
            if pattern.exists() and pattern.is_dir():
                return {
                    'type': 'directory',
                    'path': pattern
                }

        # Search for any directory matching the plugin name
        for item in marketplace_path.rglob('*'):
            if item.is_dir() and (
                item.name == plugin_name or
                item.name == f"{plugin_name}-skill" or
                item.name.replace('-', '_') == plugin_name.replace('-', '_')
            ):
                return {
                    'type': 'directory',
                    'path': item
                }

        return None

    def _run_post_install(self, plugin_path: Path):
        """Run post-install script if it exists.

        Args:
            plugin_path: Path to installed plugin
        """
        post_install = plugin_path / 'post-install.sh'
        if post_install.exists():
            try:
                subprocess.run(
                    ['bash', str(post_install)],
                    cwd=str(plugin_path),
                    check=True,
                    capture_output=True,
                    text=True
                )
                print(f"Ran post-install script for {plugin_path.name}")
            except subprocess.CalledProcessError as e:
                print(f"Warning: Post-install script failed: {e.stderr}")

    def list_installed(self) -> List[Dict]:
        """List all installed plugins.

        Returns:
            List of installed plugin information
        """
        return [
            {
                'name': name,
                **details
            }
            for name, details in self.installed.items()
        ]

    def uninstall_plugin(self, plugin_name: str) -> Dict:
        """Uninstall a plugin.

        Args:
            plugin_name: Name of plugin to uninstall

        Returns:
            Result dictionary
        """
        if plugin_name not in self.installed:
            return {
                'status': 'error',
                'message': f'Plugin {plugin_name} is not installed'
            }

        plugin_info = self.installed[plugin_name]
        plugin_path = Path(plugin_info['path'])

        try:
            if plugin_path.exists():
                shutil.rmtree(plugin_path)

            del self.installed[plugin_name]
            self._save_installed()

            return {
                'status': 'success',
                'message': f'Successfully uninstalled {plugin_name}'
            }
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to uninstall plugin: {str(e)}'
            }

    @staticmethod
    def _get_timestamp() -> str:
        """Get current timestamp as ISO format string."""
        from datetime import datetime
        return datetime.now().isoformat()
