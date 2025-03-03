# -*- mode: python ; coding: utf-8 -*-
import sys
import os
from pathlib import Path
block_cipher = None
def collect_assets():
    assets = []
    # Add icons
    for root, dirs, files in os.walk('assets/icons_new'):
        for file in files:
            file_path = os.path.join(root, file)
            target_dir = os.path.dirname(file_path)
            assets.append((file_path, target_dir))
    # Add icons
    for root, dirs, files in os.walk('assets/icons'):
        for file in files:
            file_path = os.path.join(root, file)
            target_dir = os.path.dirname(file_path)
            assets.append((file_path, target_dir))
    # Add JSON files
    for root, dirs, files in os.walk('assets/json'):
        for file in files:
            file_path = os.path.join(root, file)
            target_dir = os.path.dirname(file_path)
            assets.append((file_path, target_dir))
    return assets
a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('views/screens/*.py', 'views/screens'),
        ('views/authentication/*.py', 'views/authentication'),
        ('views/core/*.py', 'views/core'),
        ('controllers/*.py', 'controllers'),
        ('utils/*.py', 'utils'),
        ('.env', '.'),
        ('config.py', '.')
    ] + collect_assets(),
    hiddenimports=[
        'customtkinter',
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
        'PIL',
        'PIL._imagingtk',
        'PIL._tkinter_finder',
        'dotenv',
        'python-dotenv',
        'requests',
        'json',
        'os',
        'sys',
        'datetime',
        'threading',
        'darkdetect',
        'speedtest',
        '__future__',
        'builtins',
        'utils.helpers',
        'controllers.controller',
        'controllers.remove_session',
        'controllers.api_key_valid_checker',
        'views.core.main',
        'views.screens.dashboard',
        'views.screens.connect_wallet',
        'views.screens.competition',
        'views.screens.terms',
        'views.screens.competition_overview',
        'views.screens.notification',
        'views.screens.profile',
        'views.screens.system_check',
        'views.screens.system_check_docker',
        'views.screens.load_data',
        'views.screens.preprocessing',
        'views.screens.preprocessing_prograss',
        'views.screens.evaluation',
        'views.screens.history',
        'views.screens.submit',
        'views.authentication.login',
        'views.authentication.exists'
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='DevolvedAI_Athena',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,  # This ensures no terminal window
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None
)
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='DevolvedAI_Athena'
)