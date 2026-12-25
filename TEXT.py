#загрузчик
#python kvant.py info DEMO.kv6

#проверки 56/56
#python test_kvant.py

#проверка испорченного файла
#python -c "d=bytearray(open('DEMO.kv6','rb').read()); d[200]^=1; open('broken.kv6','wb').write(d)"
#python kvant.py info broken.kv6

#запуск картриджа
#python kvant.py info 25КИ243.kv6

#Самотест
#python kvant.py run 25КИ243.kv6