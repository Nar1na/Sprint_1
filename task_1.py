time_string = '1h 45m,360s,25m,30m 120s,2h 60s'

time_list = time_string.split(',')

result = 0

for time in time_list:
    units = time.split(' ')
    for unit in units:
        if 'h' in unit:
            unit = unit.replace('h', '')
            result += 60 * int(unit)
        elif 'm' in unit:
            unit = unit.replace('m', '')
            result += int(unit)
        else:
            unit = unit.replace('s', '')
            result += int(int(unit) / 60)
print(result)