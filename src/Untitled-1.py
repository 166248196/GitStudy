print(f"************欢迎进入购物车管理系统************")
cart = dict()
goodOne = ["百事可乐","3.5",25]
goodTwo = ["乐事薯片","5.5",30]
goodThress = ["Iphone18","8590",100]
goodFour = ["华为Mate80","15000",50]
goodFive = ["连衣裙","65","30"]
goods = {"G_1":goodOne,"G_2":goodTwo,"G_3":goodThress,"G_4":goodFour,"G_5":goodFive}
isend = True
while isend:
     print("1.添加购物车")
     print("2.修改购物车")
     print("3.删除购物车")
     print("4.查询购物车")
     print("5.退出购物车")
     order = int(input("请输入指令序号(1~5)："))
     match order:
         case 1:
             #先加载商品，然后再让用户选择对应的商品，然后存入到购物车
            iscontinue = True
            while iscontinue:
                print("请选择添加到购物的商品：")
                print(f"货号\t名称\t价格\t库存")
                for key in goods:
                    print(f"{key}\t{goods[key][0]}\t{goods[key][1]}\t{goods[key][2]}")
                c_number = input("请输入添加商品的货号")
                c_count  = int(input("请输入需要商品的数量"))
                if c_count > goods[c_number][2]:
                    print("抱歉库存目前没有那么多，希望您按需购买！")
                else:
                    goods[c_number][2] = goods[c_number][2]-c_count
                    cart[goods[c_number][0]] = c_count
                answer = input("您还要继续添加吗？(Y/N)")
                if answer == "N":
                    iscontinue = False
         case 2:
             #先加载购物车里的商品，然后让用户选择商品进行修改
             iscontinue = True
             while iscontinue:
                 print("您购物车里面的商品有：")
                 print(f"商品名称\t商品价格\t商品数量")
                 for k in cart.keys():
                     for k1 in goods.keys():
                         if k in goods[k1]:
                            print(f"{k}\t{goods[k1][1]}\t{cart[k]}")

                 name = input("请输入你想要修改的商品（输入商品名称）：")
                 if name in cart.keys():
                    count = int(input("请输入你要修改的商品数量："))
                    cart[name] = count
                    print("修改成功！")
                    answer = input("您要继续进行修改操作吗？(Y/N)")
                    if answer == "N":
                        iscontinue = False
                 else:
                     print("您输入的商品名称不在您的购物车内，请重新输入！")
         case 3:
             #先加载购物车里的商品，然后根据指令删除对应的商品
                iscontinue = True
                while iscontinue:
                    print("您购物车里面的商品有：")
                    print(f"商品名称\t商品价格\t商品数量")
                    for k in cart.keys():
                        for k1 in goods.keys():
                            if k in goods[k1]:
                                print(f"{k}\t{goods[k1][1]}\t{cart[k]}")
                    name = input("请输入你想要删除的商品（输入商品名称）：")
                    if name in cart.keys():
                        del cart[name]
                        print("修改成功！")
                        answer = input("您要继续进行删除操作吗？(Y/N)")
                        if answer == "N":
                            iscontinue = False
                    else:
                        print("您输入的商品名称不在您的购物车内，请重新输入！")
         case 4:
                 print("您购物车里面的商品有：")
                 print(f"商品名称\t商品价格\t商品数量")
                 for k in cart.keys():
                     for k1 in goods.keys():
                         if k in goods[k1]:
                             print(f"{k}\t{goods[k1][1]}\t{cart[k]}")
         case 5: isend = False
         case _:print("输入错误，请重新输入！")

