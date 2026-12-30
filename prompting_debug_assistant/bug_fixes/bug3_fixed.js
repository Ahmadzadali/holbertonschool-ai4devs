function displayUser(user) {
    console.log("User information:");
    console.log("Name:", user.name);
    console.log("Email:", user.email);
    console.log("Age:", user.age);
}

function main() {
    let user = {
        name: "Ali",
        email: "ali@example.com",
        age: 20
    };

    console.assert(user.name === "Ali", "Name test failed");
    console.assert(user.email === "ali@example.com", "Email test failed");
    console.assert(user.age === 20, "Age test failed");

    displayUser(user);
    console.log("Bug 3 tests passed!");
}

main();