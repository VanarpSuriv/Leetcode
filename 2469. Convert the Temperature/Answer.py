class Solution(object):
    def convertTemperature(self, celsius):
        z=[]
        farenheit=((celsius * 1.80) + 32.00)
        kelvin=celsius + 273.15
        z.append(kelvin)
        z.append(farenheit)
        return z