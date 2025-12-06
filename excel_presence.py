import os
def checkExcelPresence(inputFolder):
    try:
        for file in os.listdir(inputFolder):
            if file.endswith('.xlsx'):
                return True
            else:
                print('Excel not present...please recheck your input folder')
                return 'Excel absent'
    except Exception as e:
        print(f'Failed {e}')
        return e