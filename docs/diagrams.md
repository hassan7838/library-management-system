# Data and class diagrams

## Old data flow level 0
```mermaid
flowchart LR
  Librarian -->|menu input| OldApp[Terminal application]
  OldApp -->|SQL| OldDB[(SQLite database)]
  OldDB -->|rows| OldApp
  OldApp -->|text| Librarian
```

## Old data flow level 1
```mermaid
flowchart LR
  Librarian --> Login
  Login --> Menu
  Menu --> AddBook[Add/search books]
  Menu --> Members[Register/show members]
  Menu --> Loans[Issue/return loans]
  AddBook --> OldDB[(SQLite)]
  Members --> OldDB
  Loans --> OldDB
  OldDB --> Loans
```

## New data flow level 0
```mermaid
flowchart LR
  Librarian -->|HTTP| Browser
  Browser -->|HTTP| FastAPI
  FastAPI -->|parameterized SQL| NewDB[(SQLite)]
  NewDB -->|rows| FastAPI
  FastAPI -->|HTML/JSON| Browser
```

## New data flow level 1
```mermaid
flowchart LR
  Browser --> Login
  Login --> Security
  Security --> Router
  Router --> Repository
  Repository --> Service
  Service --> Repository
  Repository --> NewDB[(SQLite)]
  NewDB --> Repository
  Router --> Templates
  Router --> API
```

## New class diagram
```mermaid
classDiagram
  class Book
  class Member
  class Loan
  class LibraryRepository
  class LibraryService
  class LibraryError
  LibraryService --> LibraryRepository
  LibraryRepository --> Book
  LibraryRepository --> Member
  LibraryRepository --> Loan
```
