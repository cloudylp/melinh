#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Khởi tạo biến savings có giá trị bằng 1000
x = 1000

# In ra giá trị của biến savings
print(x)


# In[2]:


# Khởi tạo biến savings
savings = 1000


# Khởi tạo biến factor biểu diễn lãi suất ngân hàng
factor   = 1.1

# Tính toán số tiền và gán giá trị vào biến result
result = savings * factor ** 15

# In ra giá trị của result
print (result)


# In[3]:


# Tạo biến desc
desc = 'Data Science'

# Tạo biến profitable
profitable = True


# In[4]:


# Khai báo biến a
a = 10
# In ra kiểu dữ liệu của a
print(type(a))


# In[5]:


# In ra kiểu dữ liệu của biến savings
print(type(savings))

# In ra kiểu dữ liệu của biến factor
print(type(factor))

# In ra kiểu dữ liệu của biến desc
print(type(desc))

# In ra kiểu dữ liệu của biến profitable
print(type(profitable))


# In[6]:


# Các biến đã được khai báo sẵn cho bạn
savings = 1000
factor = 1.10
desc = "Data Science"

# Tính tích của savings và factor, lưu kết quả vào year1
year1 = savings * factor

# In ra kiểu dữ liệu của year1
print(type(year1))

# Tính tổng của desc và desc rồi lưu kết quả vào doubledesc
doubledesc = desc * 2

# In ra doubledesc
print(doubledesc)


# In[7]:


# Khai báo biến savings và result
savings = 1000
result = 1000 * 1.10 ** 15

# Sửa lại lệnh in dưới đây cho đúng
print("Tôi gửi ngân hàng $" + str(savings) + ", sau 15 năm, bây giờ tôi đã có $" + str(result) + ". Tuyệt vời!")

# Khai báo pi_string
pi_string = "3.1415926"

# Chuyển pi_string sang float: pi_float
pi_float = float(pi_string)


# In[8]:


# các biến thể hiện diện tích các phòng (m2)
hall = 11.25
kit = 18.0
liv = 20.0
bed = 10.75
bath = 9.50

# khởi tạo danh sách areas
areas = [hall, kit, liv, bed, bath]

# in ra areas
print(areas)


# In[9]:


# các biến thể hiện diện tích các phòng (m2)
hall = 11.25
kit = 18.0
liv = 20.0
bed = 10.75
bath = 9.50

# sửa lại dòng khởi tạo danh sách areas
areas = [hall, kit, "living room", liv, bed, "bathroom", bath]

# in ra areas
print(areas)


# In[10]:


# các biến thể hiện diện tích các phòng (m2)
hall = 11.25
kit = 18.0
liv = 20.0
bed = 10.75
bath = 9.50

# thông tin về ngôi nhà, biểu diễn bởi danh sách của các danh sách
house = [["hallway", hall],
         ["kitchen", kit],
         ["living room", liv]]

# in ra giá trị của house
print(house)

# in ra kiểu dữ liệu của house
print(type(house))


# In[11]:


# khởi tạo danh sách areas
areas = ["hallway", 11.25, "kitchen", 18.0, "living room", 20.0, "bedroom", 10.75, "bathroom", 9.50]

# in ra phần tử thứ hai của areas
print(areas[1])

# in ra phần tử cuối cùng của areas
print(areas[-1])

# in ra diện tích của phòng khách (living room)
print(areas[5])


# In[12]:


# khởi tạo
areas = ["hallway", 11.25, "kitchen", 18.0, "living room", 20.0, "bedroom", 10.75, "bathroom", 9.50]

# tổng diện tích của kitchen và bedroom: eat_sleep_area
eat_sleep_area = areas[3] + areas[-3] 

# in ra giá trị của eat_sleep_area
print(eat_sleep_area)


# In[13]:


# khởi tạo
areas = ["hallway", 11.25, "kitchen", 18.0, "living room", 20.0, "bedroom", 10.75, "bathroom", 9.50]

# trích xuất các phần tử của areas để khởi tạo downstairs
downstairs = areas[0:6]

# trích xuất các phần tử của areas để khởi tạo upstairs
upstairs = areas[6:-1]

# in ra downstairs và upstairs
print(downstairs)
print(upstairs)


# In[14]:


# khởi tạo
areas = ["hallway", 11.25, "kitchen", 18.0, "living room", 20.0, "bedroom", 10.75, "bathroom", 9.50]

# trích xuất các phần tử của areas để khởi tạo downstairs (cách 2)
downstairs = areas[:6]

# trích xuất các phần tử của areas để khởi tạo upstairs (cách 2)
upstairs = areas[6:]

# in ra downstairs và upstairs
print(downstairs)
print(upstairs)


# In[15]:


x = [["a", "b", "c"],
     ["d", "e", "f"],
     ["g", "h", "i"]]
x[2][0]
x[2][:2]


# In[ ]:




