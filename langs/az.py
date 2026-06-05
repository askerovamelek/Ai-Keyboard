from langs.base_lang import BaseLang

class AZ(BaseLang):

    @property
    def name(self) -> str:
        return "AZ"
    @property
    def layout(self) -> list[list[str]]:
         
         return [
            ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'],
            ['Q', 'Ü', 'E', 'R', 'T', 'Y', 'U', 'İ', 'O', 'P', 'Ö', 'Ğ'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'Ə', 'I'],
            ['Z', 'X', 'C', 'V', 'B', 'N', 'M', 'Ç', 'Ş']
            
        ]
 