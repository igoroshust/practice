### **Создание функции-конструктора**

Основное назначение - удобное повторное создание однотипных объектов

```JavaScript
"use strict";

function Book(title, author, price)
{
  /* Первый шаг: 
  this = {}; (неявно) */
  this.title = title;
  this.author = author;
  this.price = price;
  /* Последний шаг
  return this; (неявно) */
}

let book = new Book("Муму", "Тургенев", 10);
console.log( book );
```

Схема работы `new`

1. Создаётся новый пустой объект, на который указывает this
2. Выполняется тело функции, добавляя в объект новые свойства
3. Возвращается значение this

##### **Анонимная функция-конструктор**

Вызывается единожды в месте обращения (анонимная функция не может быть вызвана где-либо ещё).

```JavaScript
let car = new function() {
  this.model = "reno";
  this.go = function(){
    console.log("машина едет")
  }
}
```

### **Создать функцию копирования объектов с содержимым**

```JavaScript
"use strict";

let sourceObj = {
  one: "1",
  two: "2",
  three: "3",
  params: {width: 300, height: 100}
};

let newObj = cloneDeepObject({}, sourceObj);

console.log(
  newObj.params.height // 100
)


function cloneDeepObject(dest, obj)
{
  for(let key in obj)
    {
      if (typeof obj[key] == "object")
        {
          // Моё решение
          // for (let subKey in obj[key]) dest[key] = { subKey: obj[key][subKey] }

          // Решение учителя
          if (typeof obj[key] == "object") dest[key] = cloneDeepObject({}, obj[key]);
        }
      dest[key] = obj[key]
    }
  return dest;
}
```
