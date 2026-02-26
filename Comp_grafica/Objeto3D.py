import trimesh
import numpy as np
import open3d as o3d

# === Criar o corpo principal (esfera) ===
house = trimesh.creation.icosphere(radius=1.5, subdivisions=4)

# === Criar porta (caixa) e subtrair ===
door = trimesh.creation.box(extents=[0.6, 0.1, 1.0])
door.apply_translation([0, 1.51, -0.5])  # posicionar na frente da esfera

# === Criar janelas (cilindros) e subtrair ===
window1 = trimesh.creation.cylinder(radius=0.25, height=0.05, sections=32)
window1.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, [1, 0, 0]))
window1.apply_translation([0.9, 0, 0.5])  # janela lateral direita

window2 = window1.copy()
window2.apply_translation([-1.8, 0, 0])  # janela lateral esquerda

# === Aplicar operações booleanas ===
# Subtrair porta e janelas da esfera
try:
    shell = house.difference([door, window1, window2])
except Exception:
    # Se boolean falhar, apenas empilhar para visualização
    shell = trimesh.util.concatenate([house, door, window1, window2])

# === Converter para Open3D e exibir ===
mesh_o3d = o3d.geometry.TriangleMesh(
    vertices=o3d.utility.Vector3dVector(shell.vertices),
    triangles=o3d.utility.Vector3iVector(shell.faces)
)
mesh_o3d.compute_vertex_normals()

o3d.visualization.draw_geometries([mesh_o3d], window_name='Casa Esférica', mesh_show_back_face=True)
