# E-Commerce Application

A full-stack commerce project with a considered, responsive storefront and an ASP.NET Core API.

![Everyday storefront — labelled sample catalogue](docs/screenshots/storefront-cover.png)

[Mobile preview](docs/screenshots/storefront-mobile.png) · [Login preview](docs/screenshots/login.png)

## Experience

- Searchable collection, category filters and product-detail dialogs.
- Cart, order review and product administration connected to the existing API.
- Account registration/login with session-based browser tokens.
- Explicit local sample mode for exploring the interface without a database. Demo checkout never sends an order or processes a payment.
- Responsive layouts, keyboard focus, labelled forms and useful empty/error states.

## Stack and source

C# · ASP.NET Core 8 · Entity Framework Core · SQL Server · HTML/CSS/JavaScript

`src/app/` contains the application; `src/E-CommerceApplication.sln` opens it in Visual Studio. Controllers, DTOs, services and migrations remain browsable. The frontend is in `src/app/wwwroot/`.

## Run

For the complete application, configure `ConnectionStrings__DefaultConnection` and a private `Jwt__Key` locally. The committed signing key is intentionally empty. Issuer/audience overrides must match token validation.

```sh
dotnet restore src/app/E-CommerceApplication.csproj
dotnet tool install --global dotnet-ef --version 8.0.8
dotnet ef database update --project src/app/E-CommerceApplication.csproj
dotnet run --project src/app/E-CommerceApplication.csproj
```

Open the localhost address printed by the application. Frontend requests use the same origin. For an independent sample UI:

```sh
python3 -m http.server 8088 --directory src/app/wwwroot
```

Open `http://localhost:8088/index.html?demo=1`.

## Verification

The .NET application builds. Browser checks exercise catalogue filtering, product details, local cart/order flow, demo account boundaries and responsive layouts. Public registration now fixes the role to `User` on the server.

[Browser test instructions](tests/README.md)

Database transactions, real payment processing and deployment readiness are not established by the local demonstration.
