class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def device_info(self):
        return f"{self.brand} {self.model}"
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)
        self.storage = storage
        self.battery = battery
        self.is_on = False
    def power_on(self):
        if not self.is_on:
            self.is_on = True
            return f"{self.device_info()} is now ON."
        return f"{self.device_info()} is already ON."
    def power_off(self):
        if self.is_on:
            self.is_on = False
            return f"{self.device_info()} is now OFF."
        return f"{self.device_info()} is already OFF."
    def charge(self, percent):
        self.battery += percent
        if self.battery > 100:
            self.battery = 100
        return f"{self.device_info()} charged to {self.battery}% battery."
    def install_app(self, app_name):
        return f"Installing {app_name} on {self.device_info()}..."
class Smartwatch(Device):
    def __init__(self, brand, model, strap_color, battery):
        super().__init__(brand, model)
        self.strap_color = strap_color
        self.battery = battery
    def device_info(self):
        return f"{self.brand} {self.model} Smartwatch with {self.strap_color} strap"
    def track_steps(self, steps):
        return f"{self.device_info()} tracked {steps} steps today!"
phone = Smartphone("Samsung", "Galaxy A15", 256, 80)
watch = Smartwatch("Apple", "Watch 10", "black", 60)
print(phone.power_on())
print(phone.install_app("WhatsApp"))
print(phone.charge(30))
print(watch.device_info())
print(watch.track_steps(5000))
