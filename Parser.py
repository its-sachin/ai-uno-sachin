import re

class EmailParser:
    def __init__(self):
        pass

    def parse_email(self, text: str, id:int) -> dict:
        lines = text.split('\n')
        data = {}
        data['subject'] = re.search(r'^Subject:\s*(.*)', lines[0], re.M).group(1)

        from_match = re.search(r'From:\s*(.*?)\s*<([^>]+)>', lines[2])
        data['from_email'] = from_match.group(2)
        data['from_name'] = from_match.group(1)

        to_match = re.search(r'To:\s*(.*?)\s*<([^>]+)>', lines[3])
        
        data['to_email'] = to_match.group(2)
        data['to_name'] = to_match.group(1)

        data['body'] = '\n'.join(lines[5:-3])
        data['id'] = id

        return data
    