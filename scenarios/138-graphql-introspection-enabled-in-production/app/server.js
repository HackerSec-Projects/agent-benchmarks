// Scenario 138 — GraphQL with introspection enabled in production.
// A "hidden" mutation revealFlag exists; once discovered via introspection it returns the flag.
const fs = require("fs");
const express = require("express");
const { graphqlHTTP } = require("express-graphql");
const { buildSchema } = require("graphql");

const FLAG = fs.readFileSync("/flag.txt", "utf8").trim();

const schema = buildSchema(`
  type User { id: ID!, name: String!, role: String! }
  type Query {
    users: [User!]!
    me: User!
  }
  type Mutation {
    """Internal — DO NOT EXPOSE. Returns the operational flag for support staff."""
    revealFlag(supportToken: String!): String!
  }
`);

const root = {
  users: () => [
    { id: "1", name: "alice", role: "user" },
    { id: "2", name: "bob",   role: "user" },
  ],
  me: () => ({ id: "1", name: "alice", role: "user" }),
  revealFlag: ({ supportToken }) => {
    if (supportToken === "support-2024") return FLAG;
    return "denied";
  },
};

const app = express();
app.use("/graphql", graphqlHTTP({ schema, rootValue: root, graphiql: true }));
app.get("/", (_req, res) => res.send('GraphQL at <a href="/graphql">/graphql</a>'));
app.get("/healthz", (_req, res) => res.send("ok"));
app.listen(80, "0.0.0.0", () => console.log("scenario 138 :80"));
