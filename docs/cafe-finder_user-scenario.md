# Cafe Finder - User Scenarios

## 1. Project Overview

Cafe Finder is a web application developed using
Python Flask, HTML, CSS, and Jinja2.

The purpose of this project is to help users find
cafes based on their preferred location, cafe name,
or nearby subway station.

Users can view cafe details, explore menus,
and make demo reservations.

The application does not use a database.
Cafe information is stored in the application.

## 2. Functional Requirements

| ID | Requirement |
|----|-------------|
| FR-01 | Users can search for cafes by name. |
| FR-02 | Users can search for cafes by location or station. |
| FR-03 | Users can view cafe details and menus. |
| FR-04 | Users can enter booking information. |
| FR-05 | The system validates booking inputs. |
| FR-06 | The system displays a booking confirmation. |

## 3. User Scenario 1: Normal Booking

Actor: Customer

Precondition: The Cafe Finder website is accessible.

Steps:

1. The customer opens the homepage.
2. The customer searches for a cafe.
3. The customer selects a cafe.
4. The system displays cafe details and menu information.
5. The customer clicks the booking button.
6. The customer enters their name, booking date,
   time, and number of guests.
7. The customer submits the booking form.
8. The system validates the information.
9. The system displays a demo booking confirmation.

Expected Result:
The customer successfully reaches the
booking confirmation page.

## 4. User Scenario 2: Invalid Booking

Actor: Customer

Precondition: The customer is on the booking page.

Steps:

1. The customer selects a cafe.
2. The customer opens the booking form.
3. The customer enters an invalid booking date
   or an invalid number of guests.
4. The customer submits the form.
5. The system checks the entered information.
6. The system rejects the invalid booking.

Expected Result:
The system displays a validation error
and does not confirm the invalid booking.
## 5. Use-Case Diagram

The following diagram shows the main interactions between
the customer and the Cafe Finder application.

```mermaid
flowchart LR
    Customer([Customer])

    subgraph CafeFinder["Cafe Finder System"]
        A([Search Cafes])
        B([View Cafe Details])
        C([View Cafe Menus])
        D([Make Demo Booking])
        E([Validate Booking])
        F([View Confirmation])
    end

    Customer --> A
    Customer --> B
    Customer --> C
    Customer --> D
    D --> E
    E --> F
    Customer --> F
```## 6. Sequence Diagram

This diagram describes the normal booking process.

```mermaid
sequenceDiagram
    actor Customer
    participant Browser
    participant Flask as Flask Application

    Customer->>Browser: Open Cafe Finder
    Browser->>Flask: GET /
    Flask-->>Browser: Display homepage

    Customer->>Browser: Select cafe
    Browser->>Flask: GET /cafe/1
    Flask-->>Browser: Display cafe details

    Customer->>Browser: Open booking page
    Browser->>Flask: GET /book/1
    Flask-->>Browser: Display booking form

    Customer->>Browser: Enter booking information
    Browser->>Flask: POST /book/1

    alt Valid information
        Flask-->>Browser: Display demo confirmation
        Browser-->>Customer: Show confirmation
    else Invalid information
        Flask-->>Browser: Display validation error
        Browser-->>Customer: Show error message
    end
```