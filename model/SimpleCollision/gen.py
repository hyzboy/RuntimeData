import json, struct, os, sys
out = sys.argv[1]
pos = [(-0.5,-0.5,-0.5),(0.5,-0.5,-0.5),(0.5,0.5,-0.5),(-0.5,0.5,-0.5),(-0.5,-0.5,0.5),(0.5,-0.5,0.5),(0.5,0.5,0.5),(-0.5,0.5,0.5)]
idx = [0,1,2,0,2,3,4,6,5,4,7,6,0,4,5,0,5,1,1,5,6,1,6,2,2,6,7,2,7,3,3,7,4,3,4,0]
buf = struct.pack('<%df' % (len(pos)*3), *[c for p in pos for c in p]) + struct.pack('<%dI' % len(idx), *idx)
open(os.path.join(out,'m.bin'),'wb').write(buf)
g = {"asset":{"version":"2.0","generator":"ULRE example synthetic collision asset"},"buffers":[{"uri":"m.bin","byteLength":len(buf)}],
 "bufferViews":[{"buffer":0,"byteOffset":0,"byteLength":len(pos)*12},{"buffer":0,"byteOffset":len(pos)*12,"byteLength":len(idx)*4}],
 "accessors":[{"bufferView":0,"componentType":5126,"count":len(pos),"type":"VEC3","min":[-0.5,-0.5,-0.5],"max":[0.5,0.5,0.5]},{"bufferView":1,"componentType":5125,"count":len(idx),"type":"SCALAR"}],
 "meshes":[{"name":"cube","primitives":[{"attributes":{"POSITION":0},"indices":1}]}],
 "nodes":[
   {"name":"RenderCube","mesh":0},
   {"name":"UBX_Box","mesh":0,"translation":[2,0,0],"scale":[2,2,2]},
   {"name":"USP_Ball","mesh":0,"translation":[0,3,0]},
   {"name":"UCP_Capsule","mesh":0,"translation":[0,0,5],"scale":[1,1,2]}],
 "scenes":[{"name":"S","nodes":[0]}],"scene":0}
json.dump(g, open(os.path.join(out,'SimpleCollision.gltf'),'w'))
