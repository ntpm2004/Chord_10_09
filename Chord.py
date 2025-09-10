# Số bit định danh
m = 4
N = 2 ** m
nodes = [1, 5, 9, 12]

def tim_successor(k, nodes):
    for node in nodes:
        if node >= k:
            return node
    return nodes[0]  # quay vòng

def tao_bang_ngon_tay(nodes, m):
    bang = {}
    sorted_nodes = sorted(nodes)
    for node in sorted_nodes:
        bang[node] = []
        for i in range(m):
            bat_dau = (node + 2 ** i) % N
            ke_tiep = tim_successor(bat_dau, sorted_nodes)
            bang[node].append((bat_dau, ke_tiep))
    return bang

def in_bang_ngon_tay(bang):
    for node, table in bang.items():
        print(f"\nNút {node}:")
        for i, (bat_dau, ke_tiep) in enumerate(table):
            print(f"  Ngón {i+1}: start={bat_dau}, successor={ke_tiep}")

def kiem_tra_khoa(keys, nodes):
    for k in keys:
        print(f"Khóa {k} được lưu tại nút {tim_successor(k, nodes)}")

print("=== Bảng ngón tay ban đầu ===")
ft = tao_bang_ngon_tay(nodes, m)
in_bang_ngon_tay(ft)

print("\n=== Thêm nút 7 ===")
nodes.append(7)
nodes.sort()
ft = tao_bang_ngon_tay(nodes, m)
in_bang_ngon_tay(ft)

print("\n=== Kiểm tra khóa lưu tại nút nào ===")
kiem_tra_khoa([0, 3, 6, 10, 14], nodes)