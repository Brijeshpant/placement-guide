# 11. Tests, builds and tools

[Previous](10-modern-java.md) | [All Java pages](README.md) | [Next](12-classes-in-depth.md)

**In short:** a working program is not finished until someone else can build it with one command and trust its tests.

## A standard project

```text
my-app/
  pom.xml                       (Maven) or build.gradle.kts (Gradle)
  src/main/java/com/example/    your code
  src/main/resources/           settings
  src/test/java/com/example/    your tests
```

| Task | Maven | Gradle |
| --- | --- | --- |
| Run tests | `mvn test` | `./gradlew test` |
| Build a package | `mvn package` | `./gradlew build` |
| See libraries in use | `mvn dependency:tree` | `./gradlew dependencies` |

**Learn Maven first.** It is very common in Indian IT companies, and its fixed steps are easier to explain. Set the version with `<maven.compiler.release>25</maven.compiler.release>`.

## A good unit test

A test has three parts: **arrange**, **act**, **assert**. This is JUnit style, and it needs the JUnit library to run:

```java
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import static org.junit.jupiter.api.Assertions.*;

class EligibilityTest {
    @Test
    void rejectsStudentWithBacklog() {
        var rule = new Eligibility(7.0, 0);                 // arrange
        boolean allowed = rule.allows(8.5, 1);              // act
        assertFalse(allowed);                               // assert
    }

    @ParameterizedTest
    @CsvSource({"6.99, false", "7.00, true", "7.01, true"})  // test the edge itself
    void checksCgpaAtTheLimit(double cgpa, boolean expected) {
        assertEquals(expected, new Eligibility(7.0, 0).allows(cgpa, 0));
    }
}
```

**Good tests** check one thing, have a name that explains it, do not depend on each other, and cover the edges: empty, one, limit, too many.

## Making code testable

```java
interface Clock { int hour(); }

class Greeter {
    private final Clock clock;
    Greeter(Clock clock) { this.clock = clock; }       // the dependency is passed in
    String greet() { return clock.hour() < 12 ? "Good morning" : "Hello"; }
}

void main() {
    IO.println(new Greeter(() -> 9).greet());           // a fake clock, no waiting
    IO.println(new Greeter(() -> 15).greet());
}
```

Output:

```text
Good morning
Hello
```

This is **dependency injection**. Spring does the same thing for a whole application. For larger dependencies, a library such as Mockito creates the fakes.

## Tools worth knowing

| Tool | Use |
| --- | --- |
| `jshell` | Try a line of Java at once |
| IDE debugger | Breakpoints, step, look at variables. Learn this in week one |
| `jps`, `jstack` | List Java processes, and see what each thread is doing |
| `jcmd <pid> GC.heap_dump file.hprof` | Save the heap to look for leaks |
| Java Flight Recorder | Low-cost performance recording |
| JMH | Correct small benchmarks. A hand-made timing loop usually misleads |

## Where Spring Boot fits

Learn it **after** pages 1 to 9. For a fresher backend role, be able to build and explain:

1. A REST controller, a service and a repository, and why they are separate.
2. Input validation and clear error responses.
3. A database with JPA, and what an N+1 query is.
4. Tests for the service and the controller.
5. Settings and secrets kept outside the code.

## Common mistakes

- Tests that only check that nothing crashed.
- Testing private methods. Test the behaviour people use.
- Catching an exception in a test and forgetting to fail. Use `assertThrows`.
- Committing `target/`, `build/` or passwords.

## Interview questions

**Unit or integration test?**  
A unit test checks one piece alone, and runs fast. An integration test checks that pieces work together, such as code with a real database.

**Mock or stub?**  
A stub gives fixed answers. A mock also checks how it was called.

**What does 100% coverage prove?**  
Only that every line ran. It does not prove that the results were checked.

**What is an N+1 query?**  
One query for a list, then one more for each item in it. Fix it with a join or a batch fetch.

## Exercises

1. Write tests for the `Account` class on [page 3](03-object-oriented-java.md), including a negative deposit.
2. Take a method that reads the current date. Change it so that a test can choose the date.
3. Set a breakpoint in one of your DSA solutions and watch the variables change.

---

[Previous](10-modern-java.md) | [All Java pages](README.md) | [Next](12-classes-in-depth.md)
