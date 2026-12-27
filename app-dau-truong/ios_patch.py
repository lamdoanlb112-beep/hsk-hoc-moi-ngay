# Chỉnh Info.plist và project sau khi `npx cap add ios` (chạy trên máy Mac của GitHub).
import plistlib, re, sys, pathlib
ver, build = sys.argv[1], sys.argv[2]
pl = pathlib.Path('ios/App/App/Info.plist')
d = plistlib.loads(pl.read_bytes())
d.update({
  'CFBundleDisplayName': 'Đấu Trường Hán Tự',
  'CFBundleDevelopmentRegion': 'vi',
  'CFBundleLocalizations': ['vi'],
  'ITSAppUsesNonExemptEncryption': False,
  'UIRequiresFullScreen': True,
  'UIStatusBarStyle': 'UIStatusBarStyleLightContent',
  'UISupportedInterfaceOrientations': ['UIInterfaceOrientationPortrait'],
  'UISupportedInterfaceOrientations~ipad': ['UIInterfaceOrientationPortrait', 'UIInterfaceOrientationPortraitUpsideDown'],
  'LSApplicationCategoryType': 'public.app-category.education',
  'NSCameraUsageDescription': 'Chụp ảnh để làm ảnh đại diện trong game.',
  'NSPhotoLibraryUsageDescription': 'Chọn ảnh của bạn để làm ảnh đại diện trong game.',
  'NSPhotoLibraryAddUsageDescription': 'Lưu hình trong game vào Ảnh khi bạn chọn Lưu ảnh.',
  'NSMicrophoneUsageDescription': 'Dùng micro để nói chuyện với bạn bè trong phòng Đấu online.',
})
pl.write_bytes(plistlib.dumps(d))
pj = pathlib.Path('ios/App/App.xcodeproj/project.pbxproj')
s = pj.read_text()
s = re.sub(r'MARKETING_VERSION = [^;]+;', f'MARKETING_VERSION = {ver};', s)
s = re.sub(r'CURRENT_PROJECT_VERSION = [^;]+;', f'CURRENT_PROJECT_VERSION = {build};', s)
s = re.sub(r'TARGETED_DEVICE_FAMILY = [^;]+;', 'TARGETED_DEVICE_FAMILY = 1;', s)  # chi iPhone
pj.write_text(s)
print('Info.plist + version', ver, build)
