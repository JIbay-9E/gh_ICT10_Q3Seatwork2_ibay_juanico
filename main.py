from pyscript import display, document

def activate_ultron_ey(e):
    
    if document.getElementById('uhm'):
        document.getElementById('uhm').innerHTML = ''
    if document.getElementById('result'):
        document.getElementById('result').innerHTML = ''

    registered = document.getElementById('registered').value
    medical = document.getElementById('medical').value
    grade = document.getElementById('grade').value
    section = document.getElementById('section').value

    
    if not registered or not medical or not grade or not section:
        display('Please complete all fields.', target='result')
    else:
        if registered == 'yes':
            if medical == 'no':
                display('you cannot play for intrams', target='result')
            else:
                sec = section.lower()
                if grade == '7':
                    if sec == 'topaz':
                        display(f' You are in the intrams team  green hornets', target='result')
                    elif sec == 'emerald':
                        display(f' You are in the intrams team blue bears', target='result')
                    elif sec == 'ruby':
                        display(f' You are in the intrams team red bulldogs', target='result')
                    elif sec == 'saphire':
                        display(f' You are in the intrams team yellow tigers', target='result')
                    
                elif grade == '8':
                    if sec == 'topaz':
                        display(f' You are in the intrams team blue bears', target='result')
                    elif sec == 'emerald':
                        display(f' You are in the intrams team red bulldogs', target='result')
                    elif sec == 'ruby':
                        display(f' You are in the intrams team yellow tigers', target='result')
                    elif sec == 'saphire':
                        display(f' You are in the intrams team green hornets', target='result')
                    
                elif grade == '9':
                    if sec == 'topaz':
                        display(f' You are in the intrams team red bulldogs', target='result')
                    elif sec == 'emerald':
                        display(f' You are in the intrams team yellow tigers', target='result')
                    elif sec == 'ruby':
                        display(f' You are in the intrams team green hornets', target='result')
                    elif sec == 'saphire':
                        display(f' You are in the intrams team blue bears', target='result')
                    
                elif grade == '10':
                    if sec == 'topaz':
                        display(f' You are in the intrams team yellow tigers', target='result')
                    elif sec == 'emerald':
                        display(f' You are in the intrams team green hornets', target='result')
                    elif sec == 'ruby':
                        display(f' You are in the intrams team blue bears', target='result')
                    elif sec == 'saphire':
                        display(f' You are in the intrams team red bulldogs', target='result')
                
        else:
            display('You are not registered for intrams.', target='result')

