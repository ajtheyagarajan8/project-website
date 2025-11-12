JavaScript (JS) comes in different forms or "types," depending on where and how it's used. These types are not separate languages but different **environments**, **use cases**, or **flavors** of JavaScript. Here's a breakdown of the main ones:

---

### ⚡ 1. **Vanilla JavaScript**

* **What it is**: Plain, standard JavaScript without any libraries or frameworks.
* **Used for**: Web development in browsers.
* **Example**:

  ```js
  document.getElementById("btn").addEventListener("click", function() {
    alert("Clicked!");
  });
  ```
* **Pros**:

  * Lightweight
  * No dependencies
  * Good for performance and learning the fundamentals

---

### 💻 2. **Node.js**

* **What it is**: A **runtime** that allows JavaScript to run outside the browser, on servers.
* **Used for**: Backend development, APIs, server-side scripting, CLI tools.
* **Example**:

  ```js
  const http = require("http");

  http.createServer((req, res) => {
    res.end("Hello from Node.js!");
  }).listen(3000);
  ```
* **Key features**:

  * Built on Chrome’s V8 engine
  * Supports modules (`require`, `import`)
  * Access to the file system, network, etc.

---

### 🧩 3. **Frameworks & Libraries (like React, Angular, Vue)**

* **React.js**: UI library for building component-based interfaces (usually for SPAs).
* **Angular**: Full-fledged MVC framework by Google.
* **Vue.js**: Lightweight, progressive framework for building UIs.

> These are not types of JS per se, but ways to **structure** or **enhance** your JavaScript code.

---

### 📱 4. **React Native**

* **What it is**: A framework for building **mobile apps** using JavaScript and React.
* **Used for**: Developing cross-platform (iOS & Android) native apps.
* **Example**:

  ```js
  import { Text, View } from 'react-native';

  export default function App() {
    return (
      <View>
        <Text>Hello, mobile!</Text>
      </View>
    );
  }
  ```

---

### ⚙️ 5. **TypeScript (a Superset)**

* **What it is**: A strict syntactical superset of JavaScript that adds **static typing**.
* **Compiled to**: Regular JavaScript.
* **Why it's used**: Better tooling, fewer runtime bugs, more maintainable codebases.

---

### 🧪 6. **Testing Frameworks (Jest, Mocha, etc.)**

* JS used for writing and running **tests**.
* Not a different type, but a domain-specific use of JS.

---

### 🌐 7. **Isomorphic / Universal JavaScript**

* **What it is**: JavaScript code that can run **both on the client and server**.
* **Used in**: Frameworks like Next.js (React), Nuxt.js (Vue).
* **Why**: Better SEO, faster initial load times.

---

### 🕹️ 8. **Embedded JavaScript (EJS, JSX, etc.)**

* **EJS**: Used in templating engines for server-rendered HTML.
* **JSX**: Syntax extension used with React that allows writing HTML-like code inside JavaScript.

---

### Summary Table:

| Type / Environment         | Description                    | Use Case              |
| -------------------------- | ------------------------------ | --------------------- |
| **Vanilla JS**             | Plain JavaScript in browser    | Frontend websites     |
| **Node.js**                | JS runtime for servers         | Backend, APIs, tools  |
| **React / Angular / Vue**  | Frameworks for building UIs    | SPAs, web apps        |
| **React Native**           | JS for mobile app development  | Android / iOS apps    |
| **TypeScript**             | JS with static types           | Large-scale apps      |
| **Isomorphic JS**          | Shared client-server code      | SEO-friendly apps     |
| **JS Testing (Jest, etc)** | For unit & integration testing | Ensuring code quality |

