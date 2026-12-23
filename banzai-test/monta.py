import os
lib = open('tests/js/ffish.js', encoding='utf-8').read().replace('</script', '<\\/script')
page = open('banzai-test/pagina.html', encoding='utf-8').read()
page = page.replace('__COMMIT__', os.environ.get('GITHUB_SHA', 'locale')[:7])
page = page.replace('/*FFISH*/', lib)
open('Banco_di_prova_Banzai.html', 'w', encoding='utf-8').write(page)
