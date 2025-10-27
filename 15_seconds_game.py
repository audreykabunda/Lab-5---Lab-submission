from machine import I2C, Pin #the libraries that make assigning and communicating with pin
import time #setting time delays and intervals

#I2C connectection on bus
i2c = I2C(1, sda=Pin(14), scl=Pin(15))
clock_address = 0x68 #the address of the clock 

#defining a function that convert Binary Coded Decimal to normal numbers e.g 0x25 to 25
def bcd_to_dec(x):
    return (x >> 4) * 10 + (x & 0x0F) #4 indicates digits stored in 4 bits

def read_time():
    data = i2c.readfrom_mem(clock_address, 0x00, 3) #this tells the pico to read the data starting from 0x00 and 3 bytes: the seconds, minutes and hours
    seconds = bcd_to_dec(data[0])
    minutes = bcd_to_dec(data[1])
    hours = bcd_to_dec(data[2])
    return hours, minutes, seconds

#this returns / converts and prints the time elapsed in seconds
def to_secs(hours, minutes, seconds):
    return hours * 3600 + minutes * 60 + seconds

#intro title of the game
print("15 SECONDS GUESSING GAME!!!")
input("\nPress enter to start the timer.") #receiving user input to start

hours1, minutes1, seconds1 = read_time() #this reads the time at start 
start = to_secs(hours1, minutes1, seconds1)
print("The timer has started! = Count to 15") #\n: this prints on a new line. Something I learnt grade 11 Computer Science: Java

input("\nPress enter when you have counted 15 seconds") #receiving user input to stop timer

hours2, minutes2, seconds2 = read_time()
end = to_secs(hours2, minutes2, seconds2) #converting end time to seconds

#error handling: if timer is left to run past 23hours, 59seconds
if end < start:
    end += 86400 #24 hours

elapsed = end - start #minusing end time to start time to get how long it took you 
diff = abs(15 - elapsed) #by how many seconds you were from 15 seconds

print(f"\n{elapsed} seconds") #print the actual value of what's inside the curly bracket rather than just the word in the curly brackets
print(f"You were off by {diff} seconds!", end=" ") #end="" prints the next message below on the same line as this message

#if the time the user guesses to be 15 seconds is within a range of +2 or -2 seconds, it prints a smiley face else too bad, so sad. 
if diff > 2:
    print("womp womp")
else:
    print(":)")

#functions that saves game data in a file
with open("log.txt", "a") as log:
    log.write(f"Time: {elapsed}s")

print("\nYour result are saved to log.txt")