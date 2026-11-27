#!/usr/bin/env python3
"""Preparazione della build Unciv 5.0.3: istanza separata + mod inclusa.
Non compila da solo, ma prepara il sorgente Android per Gradle.
"""
from pathlib import Path
import sys, shutil, re, subprocess

COMMIT='4a3cae2f424e88216adcb3521f16ec38418d3bef'
ROOT=Path(__file__).resolve().parents[1]
if len(sys.argv)!=2:
    raise SystemExit('Uso: python3 engine/prepara_build.py /path/Unciv')
up=Path(sys.argv[1]).resolve()
if not (up/'android/build.gradle.kts').exists():
    raise RuntimeError('Il percorso non contiene i sorgenti Android di Unciv')
actual=subprocess.check_output(['git','rev-parse','HEAD'],cwd=up,text=True).strip()
if actual != COMMIT:
    raise RuntimeError(f'Commit Unciv inatteso {actual}; atteso {COMMIT}')

def rewrite(file,old,new):
    src=file.read_text(encoding='utf-8')
    if src.count(old)!=1: raise RuntimeError(f'Ancora non unica in {file}: {old!r} ({src.count(old)})')
    file.write_text(src.replace(old,new,1),encoding='utf-8')
    print('Modificato', file.relative_to(up))

build=up/'android/build.gradle.kts'
rewrite(build,'applicationId = BuildConfig.identifier','applicationId = "com.unciv.pontiedistretti.v052"')
strings=up/'android/res/values/strings.xml'
rewrite(strings,'<string name="app_name">Unciv</string>', '<string name="app_name">Unciv Ponti v0.5.2 TEST</string>')
launcher=up/'android/src/com/unciv/app/AndroidLauncher.kt'
method="""    // Ponte marino TEST: copia la mod inclusa nell'APK prima di creare UncivGame.
    private fun installBundledBridgeMod() {
        val assetRoot = "ponti_bundle"
        val destination = File(filesDir, "mods/Ponti-e-Distretti-ENGINE-TEST")
        val marker = File(destination, ".engine-v052-installed")
        if (marker.exists()) return
        fun copyRecursively(relativePath: String) {
            val path = if (relativePath.isEmpty()) assetRoot else "$assetRoot/$relativePath"
            val children = assets.list(path) ?: emptyArray()
            if (children.isNotEmpty()) {
                File(destination, relativePath).mkdirs()
                for (child in children)
                    copyRecursively(if (relativePath.isEmpty()) child else "$relativePath/$child")
            } else {
                val file = File(destination, relativePath)
                file.parentFile?.mkdirs()
                assets.open(path).use { input ->
                    file.outputStream().use { output -> input.copyTo(output) }
                }
            }
        }
        try {
            copyRecursively("")
            marker.writeText("0.5.2")
        } catch (e: Exception) {
            android.util.Log.e("UncivPonti", "Impossibile caricare la mod incorporata", e)
        }
    }

"""
rewrite(launcher,'    override fun onCreate(savedInstanceState: Bundle?) {',method+'    override fun onCreate(savedInstanceState: Bundle?) {')
rewrite(launcher,'        UncivFiles.preferExternalStorage = true',
        '        UncivFiles.preferExternalStorage = true\n        installBundledBridgeMod()')

payload=up/'android/assets/ponti_bundle'
if payload.exists(): shutil.rmtree(payload)
payload.mkdir(parents=True)
for name in ['jsons','Images','game.atlas','game.png','README.md']:
    source=ROOT/name
    if not source.exists(): raise RuntimeError('File mod mancante: '+str(source))
    if source.is_dir(): shutil.copytree(source,payload/name)
    else: shutil.copy2(source,payload/name)
for f in (payload/'jsons').glob('*.json'):
    import json
    json.loads(f.read_text(encoding='utf-8'))
print('Mod incorporata in', payload)
print('Application ID', 'com.unciv.pontiedistretti.v052')
