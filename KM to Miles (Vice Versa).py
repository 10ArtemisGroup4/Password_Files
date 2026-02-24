START
 INPUT Num in miles or kilometers (Num1 + unit)
 READ data
 IF Data is in Kilometers
 CONVERT = Num + unit * 0.621371 miles
OUTPUT Value + "miles"
ELSE
 CONVERT = Num  + unit * 1.609344 kilometers
OUPUT Value + "kilometers"
OUTPUT Conversion
END