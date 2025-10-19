import pybullet as p
import pybullet_data
import time

# Подключение к симулятору
print("Connecting to PyBullet...")
physicsClient = p.connect(p.GUI)  # GUI для визуализации
p.setAdditionalSearchPath(pybullet_data.getDataPath())  # Путь к встроенным моделям
print("Connected to PyBullet GUI")

# Установка гравитации и плоскости
p.setGravity(0, 0, -9.81)
try:
    print("Loading plane.urdf...")
    planeId = p.loadURDF("plane.urdf")
except Exception as e:
    print(f"Failed to load plane.urdf: {e}")
    planeId = None

# Загрузка ровера
try:
    print("Loading husky.urdf...")
    roverId = p.loadURDF("rover.urdf", [0, 0, 0.5])
except Exception as e:
    print(f"Failed to load husky/husky.urdf: {e}")
    roverId = None

# Загрузка дронпорта
# try:
#     print("Loading droneport.urdf...")
#     droneportId = p.loadURDF("droneport.urdf", [0, 0, 1.0])
# except Exception as e:
#     print(f"Failed to load droneport.urdf: {e}") 
#     droneportId = p.createMultiBody(
#         baseMass=10,
#         baseCollisionShapeIndex=p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.5, 0.5, 0.05]),
#         baseVisualShapeIndex=p.createVisualShape(p.GEOM_BOX, halfExtents=[0.5, 0.5, 0.05], rgbaColor=[0.5, 0.5, 0.5, 1]),
#         basePosition=[0, 0, 1.0]
#     )

# Загрузка дрона
try:
    print("Loading quadrotor.urdf...")
    droneId = p.loadURDF("quadrocopter.urdf", [0, 0, 2.0])
except Exception as e:
    print(f"Failed to load quadrotor.urdf: {e}")
    droneId = p.createMultiBody(
        baseMass=1,
        baseCollisionShapeIndex=p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.1, 0.1, 0.1]),
        baseVisualShapeIndex=p.createVisualShape(p.GEOM_BOX, halfExtents=[0.1, 0.1, 0.1], rgbaColor=[1, 0, 0, 1]),
        basePosition=[0, 0, 2.0]
    )

# Настройка камеры
print("Setting up camera...")
p.resetDebugVisualizerCamera(cameraDistance=5, cameraYaw=0, cameraPitch=-30, cameraTargetPosition=[0, 0, 0])

# Симуляционный цикл
print("Starting simulation loop...")
for i in range(10000):
    p.stepSimulation()
    time.sleep(1./240.)
    if i % 1000 == 0:
        print(f"Simulation step {i}")

# Отключение
print("Disconnecting from PyBullet...")
p.disconnect()