HOC_PHI = 7000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for l in lop:
        if l["ma"] == ma_lop:
            if len(l["ds_sv"]) >= l["si_so"]:
                return False
            if ma_sv in l["ds_sv"]:
                return False
            l["ds_sv"].append(ma_sv)
            return True
    return False


def xem_lop():
    tong_sv = 0
    for l in lop:
        so_da_dk = len(l["ds_sv"])
        tong_sv += so_da_dk
        print(f"{l['ma']} - {l['ten']} | Đã đăng ký: {so_da_dk}/{l['si_so']}")
    return tong_sv * HOC_PHI


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    obj_cu = None
    obj_moi = None
    for l in lop:
        if l["ma"] == lop_cu:
            obj_cu = l
        if l["ma"] == lop_moi:
            obj_moi = l

    if obj_cu is None or obj_moi is None:
        return False
    if ma_sv not in obj_cu["ds_sv"]:
        return False
    if len(obj_moi["ds_sv"]) >= obj_moi["si_so"]:
        return False
    if ma_sv in obj_moi["ds_sv"]:
        return False

    obj_cu["ds_sv"].remove(ma_sv)
    obj_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")