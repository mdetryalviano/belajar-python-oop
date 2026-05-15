class Asset:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.price = price

class AssetVehicle(Asset):
    def __init__(self, code, name, price, year):
        super().__init__(code, name, price)
        self.year = year

class AssetElectronic(Asset):
    def __init__(self, code, name, price, serial_number):
        super().__init__(code, name, price)
        self.serial_number = serial_number

class AssetBuilding(Asset):
    def __init__(self, code, name, price, area, certificate):
        super().__init__(code, name, price)
        self.area = area
        self.certificate = certificate

class AssetList:
    def __init__(self):
        self.asset_list = []
        
    def add(self, asset):
        self.asset_list.append(asset)
    
    def update(self, asset):
        if isinstance(asset, AssetVehicle):
            name = input("Name: ")
            price = input("Price: ")
            year = input("Year: ")
                
            asset.name = name
            asset.price = price
            asset.year = year
        elif isinstance(asset, AssetElectronic):
            name = input("Name: ")
            price = input("Price: ")
            serial_number = input("Serial Number: ")
                
            asset.name = name
            asset.price = price
            asset.serial_number = serial_number
        elif isinstance(asset, AssetBuilding):
            name = input("Name: ")
            price = input("Price: ")
            certificate = input("Certificate: ")
            area = input("Area: ")
                
            asset.name = name
            asset.price = price
            asset.certificate = certificate
            asset.area = area
    
    def remove(self, asset):
        self.asset_list.remove(asset)
        
    def take_asset(self, code):
        for asset in self.asset_list:
            if asset.code == code:
                return asset
        return None

class ApplicationAssetManagement:
    def __init__(self):
        self.asset_list = AssetList()

    def run(self):
        while True:
            print("1. Add Asset")
            print("2. See My Assets")
            print("3. Quit")
            userInput = int(input("Choose menu: "))

            if userInput == 1:
                self.run_add_asset()
            elif userInput == 2:
                self.run_see_my_assets()
            elif userInput == 3:
                break
            else:
                print("Invalid number")

    def run_add_asset(self):
        while True:
            print("1. Add Vehicle")
            print("2. Add Electronic")
            print("3. Add Building")
            print("4. Back")
            userInput = int(input("Choose menu: "))

            if userInput == 1:
                self.run_add_vehicle()
            elif userInput == 2:
                self.run_add_electronic()
            elif userInput == 3:
                self.run_add_building()
            elif userInput == 4:
                break
            else:
                print("Invalid number")
            
            print("Success add asset")
                
    def run_add_vehicle(self):
        print("Add Vehicle")
        code = input("Code: ")
        name = input("Name: ")
        price = input("Price: ")
        year = input("Year: ")
        
        vehicle = AssetVehicle(code, name, price, year)
        self.asset_list.add(vehicle)
        
    def run_add_electronic(self):
        print("Add Electronic")
        code = input("Code: ")
        name = input("Name: ")
        price = input("Price: ")
        serial_number = input("Serial Number: ")
        
        electronic = AssetElectronic(code, name, price, serial_number)
        self.asset_list.add(electronic)
        
    def run_add_building(self):
        print("Add Building")
        code = input("Code: ")
        name = input("Name: ")
        price = input("Price: ")
        certificate = input("Certificate: ")
        area = input("Area: ")
        
        building = AssetBuilding(code, name, price, certificate, area)
        self.asset_list.add(building)

    def run_see_my_assets(self):
        for asset in self.asset_list.asset_list:
            self.format_asset(asset)
            
            print("Menu")
            print("1. Edit Asset")
            print("2. Remove Asset")
            print("3. Back")
            
            userInput = int(input("Choose menu:"))

            if userInput == 1:
                self.run_edit_asset()
            elif userInput == 2:
                self.run_remove_asset()
                
    def run_remove_asset(self):
        code = input("Code:")
        asset = self.asset_list.take_asset(code)
        
        if asset is None:
            print(f"Asset with code {code} not found")
        else:
            self.asset_list.remove(asset)
            
            print("Asset successfuly removed")
                
    def run_edit_asset(self):
        code = input("Code:")
        asset = self.asset_list.take_asset(code)
        
        if asset is None:
            print(f"Asset with code {code} not found")
        else:
            self.asset_list.update(asset)
            
            print("Asset successfuly changed")

    def format_asset(asset):
        if isinstance(asset, AssetVehicle):
            print("Asset Vehicle")
            print("Code:", asset.code)
            print("Name:", asset.name)
            print("Price:", asset.price)
            print("Year:", asset.year)
            print()
        elif isinstance(asset, AssetElectronic):
            print("Asset Electronic")
            print("Code:", asset.code)
            print("Name:", asset.name)
            print("Price:", asset.price)
            print("Serial Number:", asset.serial_number)
            print()
        elif isinstance(asset, AssetBuilding):
            print("Asset Building")
            print("Code:", asset.code)
            print("Name:", asset.name)
            print("Price:", asset.price)
            print("Area:", asset.area)
            print("Certificate:", asset.certificate)
            print()
            
if __name__ == "main":
    app = ApplicationAssetManagement()
    app.run()
    print("Finish")