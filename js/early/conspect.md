### **Методы строк**

```JavaScript
let str = "Hello!\nI\'m a JS";

// Перебор символов строки
for(let ch of "Hello") console.log(ch);

console.log(
    str.length, // 15
    str.toLowerCase(), // i'm a js
    str.charAt(4), // o - вывод символа по индексу
    str[4], // o - вывод символа по индексу
    str.indexOf("el"), // 1
    str.lastIndexOf("el"), // 1 - поиск с конца
    str.includes("fd"), // false
    str.startsWith("He"), // true
    str.endsWith("sd"), // false
    str.slice(0, 5), // Hello
    str.substring(11, 3), // I'm  lo!- аргумент start может быть больше аргумента end (slice так не может)
    str.substring(3, 11), // I'm - аргумент start может быть больше аргумента end (slice так не может)
    "Америка".localeCompare("Japan"), // -1 - сравнение строк (-1 - меньше, 0 - равно, 1 - больше)
    "A".codePointAt(0), // 65 - получение значения символа
    " AAAAAA ".trim(), // AAAAAA
    "Abc".repeat(5), // AbcAbcAbcAbcAbc
);
```

### **Числовые методы**

Math.pow() - возведение числа в степень

```JavaScript
Math.pow(5, 2) // 25
```

Math.min() / Math.max() - выделение максимального/минимального числа из последовательности

```JavaScript
Math.min(10, 5) // 5
Math.max(10, 5) // 10
```

Math.random() - генерация случайных чисел

```JavaScript
// Вывод случайного числа 10 раз
for (let i = 0; i < 10; ++i)
    console.log(Math.random());
```

parseInt / parseFloat - выделение числа из строки

```javascript
let arg = "12pt";
let flt = "13.5px";

console.log(
    parseInt(arg), // 12
  	parseFloat(flt) // 13.5
)
```

isNaN - проверка, является ли аргумент нечислом

```JavaScript
isNaN(NaN) // true
isNaN("1") // false
```

isFinite - проверка, является ли выражение конечным числом

```JavaScript
isFinite("15") // true
isFinite(Infinity) // false
```

Математические методы

```JavaScript
let dig = 1.5;
let f = Math.floor(dig); // 1 - Округление к наименьшему целому 
let c = Math.ceil(dig); // 2 - Округление к наибольшему
let r = Math.round(1.4); // 1 - Обычное округление
let r1 = Math.round(1.5); // 2

// Округление до 100-знака
let value = 1.23456;
let rnd = Math.round(value*100)/100; // 1.23

let fx = value.toFixed(2); // 1.23
```

Number.toString(base) - возводит число (Number) в систему счисления base

```JavaScript
let num = 255;

num.toString(16)  // ff
num.toString(2)  // 11111111

// Альтернативная запись через точку
255..toString(2) // ff
```

### **Перебор двумерных массивов**

```JavaScript
let matrix = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9]
];

// for of
for (let row of matrix)
{
  let cols = "";
  for (let val of row)
    {
      cols += val + " ";
    }
  console.log(cols.trimEnd());
}

// for
for(let i = 0; i < matrix.length; ++i){
  let cols = "";
  for (let j = 0; j < matrix[i].length; ++j)
    cols += matrix[i][j] + " ";
  console.log(cols);
}
```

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
