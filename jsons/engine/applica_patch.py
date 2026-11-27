#!/usr/bin/env python3
'''Applica prototipo Engine-Ponte Marino a un clone sorgente di Unciv.
Uso: python applica_patch.py /percorso/Unciv
Non modifica i file se una delle ancore non coincide. Per tornare indietro: git restore ...
Non produce automaticamente un APK.
'''
from pathlib import Path
import sys

T=Path('core/src/com/unciv/logic/map/tile/Tile.kt')
I=Path('core/src/com/unciv/logic/map/tile/TileImprovementFunctions.kt')
U=Path('core/src/com/unciv/logic/map/mapunit/MapUnit.kt')
M=Path('core/src/com/unciv/logic/map/mapunit/movement/UnitMovement.kt')
C=Path('core/src/com/unciv/logic/map/mapunit/movement/MovementCost.kt')
P=Path('core/src/com/unciv/logic/map/MapPathing.kt')

# Upstream source pinned to Unciv 5.0.3 (commit 4a3cae2). MapUnit anchor fixed 2026-11-27.
EDITS={
 T:[('    @Readonly fun isCityCenter(): Boolean = isCityCenterInternal',
'''    @Readonly fun isCityCenter(): Boolean = isCityCenterInternal
    /** Ponti e Distretti: improvement on a genuine coastal-water tile.
     *  No naturalWonder, no hills, so canBeSettled() still rejects the tile. */
    @Readonly fun hasMarineBridge(): Boolean = isWater && baseTerrain == "Coast"
            && !improvementIsPillaged && improvement?.startsWith("Ponte marino") == true''')],
 I:[('RoadStatus.entries.any { it.name == improvement.name } -> !tile.isWater',
     'RoadStatus.entries.any { it.name == improvement.name } -> (!tile.isWater || tile.hasMarineBridge())'),
    ('                tile.setImprovementBasic(improvement)\n                improvementFieldHasChanged = true',
'''                tile.setImprovementBasic(improvement)
                // A newly constructed bridge is also a road, without replacing the marine terrain.
                if (tile.hasMarineBridge() && tile.roadStatus == RoadStatus.None)
                    tile.setRoadStatus(RoadStatus.Road, civToActivateBroaderEffects)
                improvementFieldHasChanged = true''')],
 U:[('    fun isEmbarkedAt(tile: Tile): Boolean {\n        if (!baseUnit.isLandUnit) return false\n        if (cache.canMoveOnWater) return false\n        return tile.isWater\n    }',
     '    fun isEmbarkedAt(tile: Tile): Boolean {\n        if (!baseUnit.isLandUnit) return false\n        if (cache.canMoveOnWater) return false\n        return tile.isWater && !tile.hasMarineBridge()\n    }')],
 M:[('if (tile.isWater && unit.baseUnit.isLandUnit && !unit.cache.canMoveOnWater)',
     'if (tile.isWater && !tile.hasMarineBridge() && unit.baseUnit.isLandUnit && !unit.cache.canMoveOnWater)'),
    ('if (!(unit.baseUnit.isLandUnit && tile.isWater && !unit.cache.canMoveOnWater)',
     'if (!(unit.baseUnit.isLandUnit && tile.isWater && !tile.hasMarineBridge() && !unit.cache.canMoveOnWater)')],
 C:[('if (from.isLand != to.isLand && unit.baseUnit.isLandUnit && !unit.cache.canMoveOnWater)',
'''if ((from.isWater && !from.hasMarineBridge()) != (to.isWater && !to.hasMarineBridge())
            && unit.baseUnit.isLandUnit && !unit.cache.canMoveOnWater)'''),
    ('return if (from.isWater && to.isLand) unit.cache.costToDisembark ?: 100f',
     'return if (from.isWater && !from.hasMarineBridge()) unit.cache.costToDisembark ?: 100f')],
 P:[('        if (tile.isWater) return false', '        if (tile.isWater && !tile.hasMarineBridge()) return false')]
}

def apply(root:Path):
  staged={}
  for rel,edits in EDITS.items():
    file=root/rel
    if not file.exists(): raise RuntimeError(f'Manca sorgente: {file}')
    text=file.read_text(encoding='utf-8-sig')
    oldtext=text
    for old,new in edits:
       if text.count(old)!=1:
          if text.count(new)==1: raise RuntimeError(f'Patch già presente su {rel}: interrompo per evitare una doppia applicazione')
          raise RuntimeError(f'Codice diverso dalla versione verificata in {rel}; ancora non trovata:\n{old}')
       text=text.replace(old,new,1)
    staged[file]=text
    print('VALIDATO',rel)
  # Write only once ALL source anchors are confirmed.
  for file,newtext in staged.items():file.write_text(newtext,encoding='utf-8')
  print('Applicata la patch a',len(staged),'file Kotlin. Ora serve compilare e testare Unciv.')

if __name__=='__main__':
 if len(sys.argv)!=2:
  print('Uso: python applica_patch.py PERCORSO_CLONE_UNCIV');sys.exit(2)
 apply(Path(sys.argv[1]).expanduser().resolve())
