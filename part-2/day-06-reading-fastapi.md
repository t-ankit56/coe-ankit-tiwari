# Part 2 · Day 6 — Reading & Reviewing Real FastAPI Code

**Date completed:** 22/12/2026 · **Time spent:** ~6 hours

Codebase: [Full Stack FastAPI Template](https://github.com/fastapi/full-stack-fastapi-template) at commit [`a79cf1c`](https://github.com/fastapi/full-stack-fastapi-template/tree/a79cf1cd4c4b3884b24a9361844726736ae423fb). All code links below point to that commit, so the line numbers stay correct.

## Success criteria

| Criterion (copied from the planner) | Done? | Evidence (link or section below) |
| --- | --- | --- |
| Runs an unfamiliar FastAPI and React app locally | Yes | [Exercise 1](#exercise-1-run-the-app-locally) |
| Traces a request end to end by hand and explains it accurately | Yes | [Exercise 2](#exercise-2-trace-creating-an-item) · [Exercise 3](#exercise-3-how-it-works-and-why) |
| Explains a new pattern in own words | Yes | [Exercise 4](#exercise-4-a-pattern-new-to-me-dependency-injection-with-depends) |
| Writes a balanced code review with strengths and questions | Yes | [Exercise 5](#exercise-5-review-of-a-merged-pull-request) |
| Presents the traced flow clearly | No | [Reflection](#reflection) |

## Key learnings

### Reading code I did not write

Start from something I can see, the request in the browser's Network tab, and follow it one hop at a time, asking "who calls this, and what does it call next?". When Cmd+click leads into a library (`handleSubmit`, `useMutation`), stop, learn what the library does with the function I gave it, and go back to the project's own code. The URL is the only link between React and FastAPI, so it is how to cross from one to the other.

### Code that runs later

Much of the frontend code only sets things up. `useMutation({...})` sends nothing; it describes what to do when `mutation.mutate()` is called and what to do with the reply. FastAPI works the same way on the backend: the route lists what it needs, and FastAPI decides when to call each dependency.

### One job per layer

The form only deals with the form, the generated client builds the request, the dependencies check the login and open the session, and the route only saves the item. Each part is small because the others do their own job.

### What to look for in a code review

Google's guide puts design first, then functionality, complexity, tests and naming. It also says to look beyond the diff at the code around it, and to point out good things, not only problems. Checking the code around the change is how I found that a later pull request made the 403 question in my review more important.

## Exercises

### Exercise 1: Run the app locally

The template's own guide uses Docker for Postgres. Docker is not installed on this machine, so the app ran without it:

- **Tools:** uv, bun and a Postgres 18 build (the template's Postgres version), all in a local folder outside the repo, with no admin rights needed.
- **Start:** one script starts Postgres, runs the migrations and creates the first user (`scripts/prestart.sh`), then starts the backend (`fastapi dev`, port 8000) and the frontend (Vite, port 5173).
- **Not run:** Mailpit, which only catches emails such as password resets. Creating an item does not need it.


### Exercise 2: Trace creating an item

Action traced: **create an item** from the Items page (Add Item, fill in the title, Save).

| # | Hop | Code | What happens |
| --- | --- | --- | --- |
| 1 | Form and submit | [`AddItem.tsx` L33-70](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/frontend/src/components/Items/AddItem.tsx#L33-L70) | A zod schema says the title is required. react-hook-form's `handleSubmit` checks the input against it and only then calls `onSubmit`. `onSubmit` calls `mutation.mutate(data)`, and the mutation's `mutationFn` calls `ItemsService.createItem`. |
| 2 | Generated API client | [`sdk.gen.ts` L307-318](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/frontend/src/client/sdk.gen.ts#L307-L318) | `createItem` sends `POST /api/v1/items/` with the form data as JSON and marks the call as needing a bearer token. The file is generated from the backend's OpenAPI schema, not written by hand. |
| 3 | Server address and token | [`main.tsx` L17-38](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/frontend/src/main.tsx#L17-L38) | The client is set up once: the server address comes from `VITE_API_URL` (`http://localhost:8000`) and the token from `localStorage`, where the login page saved it. It is sent as `Authorization: Bearer <token>`. Any 401 or 403 deletes the token and goes to `/login`. |
| 4 | Building the URL | [`main.py` L35](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/app/main.py#L35) · [`api/main.py` L10](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/app/api/main.py#L10) · [`items.py` L10](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/app/api/routes/items.py#L10) | The path is built in three places: `/api/v1` on the app, the items router added to the API router, and `/items` on the items router. With `@router.post("/")` this gives `POST /api/v1/items/`. |
| 5 | Route | [`items.py` L61-72](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/app/api/routes/items.py#L61-L72) | `create_item` handles the request. It takes three inputs, `session`, `current_user` and `item_in`, and FastAPI prepares all three before the function body runs. |
| 6 | Body validation | [`models.py` L70-77](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/app/models.py#L70-L77) | `item_in: ItemCreate` is read from the JSON body. The title must be 1 to 255 characters and the description is optional. A bad body gets a 422 and the route never runs. The backend checks again because the API can be called without the form. |
| 7 | Dependencies: session and current user | [`deps.py` L16-49](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/app/api/deps.py#L16-L49) | `get_db` opens one database session per request and closes it after the response. `get_current_user` reads the token (401 if missing), checks its signature and expiry (403), loads the user (404) and checks they are active (400). |
| 8 | Saving, table model and response model | [`items.py` L68-72](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/app/api/routes/items.py#L68-L72) · [`models.py` L86-100](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/backend/app/models.py#L86-L100) | The input becomes an `Item` (the only class with a table) with `owner_id` taken from the token, never from the body. `add`, `commit` and `refresh` insert it and reload it. The reply is filtered through `ItemPublic`: title, description, id, owner_id and created_at. |
| 9 | Back on screen | [`AddItem.tsx` L57-65](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/frontend/src/components/Items/AddItem.tsx#L57-L65) · [`items.tsx` L12-17](https://github.com/fastapi/full-stack-fastapi-template/blob/a79cf1cd4c4b3884b24a9361844726736ae423fb/frontend/src/routes/_layout/items.tsx#L12-L17) | On success a message is shown, the form is cleared and the dialog closes. In every case the `["items"]` query is marked stale, so TanStack Query fetches `GET /api/v1/items/` again and the list shows the new item. |

The whole path:

```
Form → zod check → onSubmit → mutation.mutate → ItemsService.createItem
  → POST /api/v1/items/ + Bearer token
  → FastAPI: check body (422) → get_db → token → user (401/403/404/400)
  → create_item: owner from token → INSERT → reply with ItemPublic
  → message, close dialog → invalidate ["items"] → GET /api/v1/items/ → list updates
```

### Exercise 3: How it works and why

**How it works.** Creating an item crosses three layers, and each one has a single job. The React component only deals with the form: it checks the input, shows messages and closes the dialog. It does not build URLs or add headers. That is done by a generated API client, which is set up once in `main.tsx` with the server address and a function that reads the login token. FastAPI receives the request and, before the route runs, uses the parameter types to prepare everything the route needs: the body is checked against `ItemCreate`, a database session is opened, and the token is turned into a user. The route itself is five lines: build an `Item`, set its owner from the token, save it and return it. FastAPI then filters the reply through `ItemPublic`. Back in React, the create form and the list never talk to each other. The form marks the `["items"]` query as stale, and TanStack Query fetches the list again.

**Why I think it was designed this way:**

- **Separate models for input, storage and output.** `ItemCreate` is what a client may send, `Item` is what is stored, and `ItemPublic` is what is returned. A client cannot set `id` or `owner_id`, and for users the table's `hashed_password` is never sent back. The rules come from the class definitions instead of checks spread across the routes.
- **Dependencies instead of setup code in each route.** Every route that needs a logged-in user just declares `current_user: CurrentUser`. The login check is written once in `deps.py` and cannot be forgotten in a new route. Routes stay short, and tests can replace a dependency.
- **The owner comes from the token, not the body.** This is a security choice: no one can create an item in someone else's name by editing the request.
- **A generated client instead of hand-written fetch calls.** The frontend's types and URLs come from the backend's OpenAPI schema. If a backend field changes, regenerating the client makes the TypeScript compiler point at every place that breaks.
- **Validation twice.** The zod check gives quick feedback in the form. The backend check protects the data, because the API can be called directly.
- **Cache invalidation instead of updating the list by hand.** After a change, marking `["items"]` as stale is simpler than editing a local copy of the list, and the list always matches the server. The cost is one extra request.
- **One error handler for the whole app.** 401 and 403 are handled once in `main.tsx` for every query and mutation, so no screen has to deal with an expired login. The [review below](#exercise-5-review-of-a-merged-pull-request) asks whether 403 belongs there.

### Exercise 4: A pattern new to me: dependency injection with `Depends`

In FastAPI a route can ask for something by declaring it as a parameter, and FastAPI provides it. `Depends(f)` means "before this route runs, call `f` and give me what it returns".

```python
def get_db():
    with Session(engine) as session:
        yield session            # the route runs here; afterwards the session closes

SessionDep = Annotated[Session, Depends(get_db)]

def create_item(session: SessionDep, current_user: CurrentUser, item_in: ItemCreate): ...
```

How it works in the template:

- **The route only says what it needs.** It does not open a session or read a header itself.
- **Dependencies can have dependencies.** `get_current_user` needs a session and a token, and FastAPI resolves the whole chain. Within one request each dependency runs once, so the route and `get_current_user` share the same session.
- **`yield` gives cleanup.** Code after the `yield` in `get_db` runs after the response, so the session is always closed.
- **Failing early.** If a dependency raises an `HTTPException`, for example a bad token, the route body never runs.
- **`Annotated` aliases** (`SessionDep`, `CurrentUser`) keep the route signatures short and the same everywhere.

Why it helps: shared setup such as logging in and opening a database session is written once and reused. Routes are easy to read, and in tests a dependency can be swapped with `app.dependency_overrides`, for example to use a test database or a fake user.


### Exercise 5: Review of a merged pull request

Pull request: [#1501 Redirect the user to login if we get 401/403](https://github.com/fastapi/full-stack-fastapi-template/pull/1501) (merged February 2025). Reviewed against Google's [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html).

**What it does:** if any API call fails with 401 or 403, the app deletes the saved token and sends the user to the login page.

**Strengths**

1. **Design:** the error is handled in one place. The handler is attached to TanStack Query's `QueryCache` and `MutationCache`, so it covers every query and every mutation in the app. No component has to handle an expired login itself.
2. **Tests:** the test is in the same pull request as the code, as the guide asks. It sets an invalid token, opens a protected page and checks that the user ends up on `/login`.

**Questions**

1. **Functionality:** the backend uses 403 for two different things: an invalid token (`deps.py`, `get_current_user`) and "not enough permissions" (`deps.py`, `get_current_active_superuser`, and some routes in `users.py`). With this change, a logged-in user who is refused something is logged out instead of being shown an error. Should only 401, or only the invalid-token 403, log the user out? A later pull request ([#1543](https://github.com/fastapi/full-stack-fastapi-template/pull/1543)) also changed `items.py` from 400 to 403 for other users' items, so this case became more common.
2. **Tests:** the test only covers an invalid token while loading a page, which is a query. Nothing tests the mutation path, such as saving a form with an expired token, or a 401 response. Should there be tests for those too?

**Nit (Style):** the pull request also reorders imports in `main.tsx`. The guide suggests keeping cleanups like that in a separate pull request, so the real change is easier to see.

## Reflection

Understanding React was difficult. I knew how to trace a request from network tab to backend, but there were few functions like mutation in which I needed claude's help to understand. Using claude makes it easy to understand new language and other people's code thus making our work faster. Also, first draft of  PR review can be created by claude because it is easy for claude to look at the dependencies and the complexity thereby making the review work faster. But it is necessary to review claude's work before submitting anything.

## AI use

- **Claude Code:** installed uv, bun and Postgres without Docker and wrote the start script. I ran the script and checked the app in the browser.
- **Claude Code:** guided the trace with the file and line for each hop, and explained each step when I got stuck, including `handleSubmit`, `useMutation`, the generated API client, `MutationCache` and TanStack Query.
- **Claude Code:** suggested pull requests to review, and drafted the review of #1501.

## Changes after review

- None yet.
