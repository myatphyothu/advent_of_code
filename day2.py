

def report_is_safe(elements, safe_threshold=(1, 3)):

    # invalid report
    if len(elements) <= 1:
        return False
    
    def difference_is_within_threshold(current, previous):
        diff = abs(current - previous)
        return diff >= safe_threshold[0] and diff <= safe_threshold[1]
    
    increasing = False
    for i in range(1, len(elements)):
        if i == 1:
            if elements[i] < elements[i - 1]:
                if not difference_is_within_threshold(elements[i], elements[i - 1]):
                    return False

                increasing = False
            elif elements[i] > elements[i - 1]:
                if not difference_is_within_threshold(elements[i], elements[i - 1]):
                    return False

                increasing = True
            else:
                return False
        else:
            if increasing is True:
                # expect the current element to be greater than the previous one
                if elements[i] <= elements[i - 1]:
                    return False
                else:
                    if difference_is_within_threshold(elements[i], elements[i - 1]):
                        continue
                    else:
                        return False
            else:
                # expect the current element to be less than the previous one
                if elements[i] >= elements[i - 1]:
                    return False
                else:
                    # the diff is within the safe threshold
                    if difference_is_within_threshold(elements[i], elements[i - 1]):
                        continue
                    else:
                        return False
    return True


def determine_safe_reports(reports):
    safe_reports = 0
    for line in reports:
        items = [int(x) for x in line.split(" ")]
        if report_is_safe(items):
            safe_reports += 1
            print(line)
    print(f"total safe reports: {safe_reports}")

def main():
    with open("inputs/day2.txt") as f:
        reports = f.read().splitlines()
    determine_safe_reports(reports)

if __name__ == "__main__":
    main()
