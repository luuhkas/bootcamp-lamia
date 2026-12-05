lockdown = False
grana = 130

# o teste escolhe o texto que vai ficar em status
status = 'Em casa' if lockdown or grana <= 100 else 'Uhuuuu'

print(f'{status}')