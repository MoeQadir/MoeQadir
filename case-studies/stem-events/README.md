# STEM Events Database

**University coursework · Relational database design and SQL**

## The problem

An event listing needs to show the venue and available ticket information without repeating the venue details in every booking record. The same venue may host several events, and each event may have different ticket options.

## Design and queries

I designed a relational schema for events, venues and tickets in third normal form (3NF). I wrote SQL queries to retrieve related records using joins.

A useful way to check the design is to ask what happens when a venue changes its name. Keeping the name in the venue record means that the change can be made once. An event listing can then retrieve the updated name through its relationship with the venue.

## What I learned

When a query joins events to tickets, a single event can appear more than once. The first question to ask is whether the result should contain one row per event or one row per ticket. That choice determines how to structure the query and interpret the result.

This is a coursework summary. It requires no software setup or access to the original data.

[Back to the portfolio](../../README.md)
