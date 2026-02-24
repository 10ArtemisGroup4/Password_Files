DISPLAY[‘Welcome to IBM Corporation Flight Departures!’]
DISPLAY[‘Here are our available flights. Which Country do you want to visit?’]
INPUT <menu [‘>>> ‘]
DISPLAY "Choose your Continent"
DEFINE Continents = [Africa, North America, South America, Asia, Europe, Antarctica, Australia]
DEFINE country_by_continent

Africa = [Nigeria, South Africa, Egypt, Kenya, and Ethiopia]
North America = [ United States, Canada, Mexico, Cuba, and Dominican Republic.]
South America = [Brazil, Argentina, Colombia, Peru, and Chile.]
Asia = [China, India, Japan, Indonesia, and South Korea.]
Europe = [Russia, Germany, United Kingdom, France, and Italy.]
Australia = [New Zealand, Fiji, Papua New Guinea, and Samoa.]

DEFINE Flightlist_by_continent

"Africa"
    ADD ("Nigeria", "10:30 AM") TO FlightList
    ADD ("South Africa", "12:00 PM") TO FlightList
    ADD ("Egypt", "03:45 PM") TO FlightList
    ADD ("Kenya", "06:20 PM") TO FlightList
    ADD ("Ethiopia", "11:15 PM") TO FlightList
"North America"
    ADD ("United Statesk", "11:30 AM") TO FlightList
    ADD ("Canada", "1:00 PM") TO FlightList
    ADD ("Mexico", "04:45 PM") TO FlightList
    ADD ("Cuba", "07:20 PM") TO FlightList
    ADD ("Dominican Republic", "12:15 PM") TO FlightList
"South America"
    ADD ("Brazil", "12:30 AM") TO FlightList
    ADD ("Argentina", "2:00 PM") TO FlightList
    ADD ("Colombia", "04:45 PM") TO FlightList
    ADD ("Peru", "08:20 PM") TO FlightList
    ADD ("Chile", "1:15 PM") TO FlightList
"Asia"
    ADD ("China", "4:30 AM") TO FlightList
    ADD ("India", "11:00 PM") TO FlightList
    ADD ("Japan", "03:45 AM") TO FlightList
    ADD ("Indonesia", "12:20 PM") TO FlightList
    ADD ("South Korea", "11:15 PM") TO FlightList
"Europe"
    ADD ("Russia", "12:30 AM") TO FlightList
    ADD ("Germany", "1:00 PM") TO FlightList
    ADD ("United Kingdom", "2:45 PM") TO FlightList
    ADD ("France", "9:20 PM") TO FlightList
    ADD ("Italy", "1:15 PM") TO FlightList
"Australia"
    ADD ("New Zealand", "8:30 AM") TO FlightList
    ADD ("Fiji", "7:00 PM") TO FlightList
    ADD ("Papa New Guinea", "5:45 PM") TO FlightList
    ADD ("Samoa", "09:20 PM") TO FlightList
WHILE True
IF Menu is equals to Chosen Continent
DISPLAY "Flightlist:" + (Chosen Continent)

FOR EACH Flight IN FlightList DO
        DISPLAY "Destination: " + Flight.Destination
        DISPLAY "Departure Time: " + Flight.DepartureTime
REPEAT
REPEAT UNTIL
AGAIN is equal INPUT [‘Do you want to exit? (Yes/No): ’]
IF AGAIN is equals [‘Yes’, ‘yes’]
REPEAT
IF AGAIN is equals [‘No’, ‘no’]
BREAK

END