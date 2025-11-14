# -*- mode: python ; coding: utf-8 -*-


block_cipher = None


a = Analysis(
    ['main.py',
    'E:\\AppDemo\\common\\apk.py',
    'E:\\AppDemo\\common\\image_processing.py',
    'E:\\AppDemo\\common\\info_log.py',
    'E:\\AppDemo\\common\\network.py',
    'E:\\AppDemo\\common\\read_use_case.py',
    'E:\\AppDemo\\common\\report.py',
    'E:\\AppDemo\\common\\screen_recording.py',
    'E:\\AppDemo\\common\\server_config.py',
    'E:\\AppDemo\\functions\\assertion.py',
    'E:\\AppDemo\\functions\\base.py',
    'E:\\AppDemo\\functions\\base_find_element.py',
    'E:\\AppDemo\\functions\\mobile_operation.py'],
    pathex=[],
    binaries=[],
    datas=[
    ('E:\\AppDemo\\apk','apk'),
    ('E:\\AppDemo\\config','config'),
    ('E:\\AppDemo\\config\\service.ini','config'),
    ('E:\\AppDemo\\log','log'),
    ('E:\\AppDemo\\pic','pic'),
    ('E:\\AppDemo\\reports','reports'),
    ('E:\\AppDemo\\testcase','testcase'),
    ('E:\\AppDemo\\target_pic','target_pic'),
    ('E:\\AppDemo\\testcase\\任务管理.xlsx','testcase'),
#    ('E:\\AppDemo\\testcase\\登录.xlsx','testcase'),
#    ('E:\\AppDemo\\testcase\\入库.xlsx','testcase'),
#    ('E:\\AppDemo\\testcase\\出库.xlsx','testcase'),
#    ('E:\\AppDemo\\testcase\\条码调账.xlsx','testcase'),
#    ('E:\\AppDemo\\testcase\\库存查询.xlsx','testcase'),
    ('E:\\AppDemo\\testcase\\error.xlsx','testcase'),
    ('E:\\AppDemo\\mainflow\\G-WMS.ico','.')
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='E:\\AppDemo\\mainflow\\G-WMS.ico',
)
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='main',
)


# 打包需要修改的文件路径
# image_processing.py 2处
# read_use_case.py 4处
# server_config.py 1处
# base.py 3处
# main.py 2处
# report.py 1处