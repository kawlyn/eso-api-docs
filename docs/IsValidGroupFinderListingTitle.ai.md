+++
title = "IsValidGroupFinderListingTitle"
api_version = "101051"
category = "Group & Instance"
+++

# IsValidGroupFinderListingTitle

Checks if a provided group title string is valid and returns a violation code if it is not.

## Signature

```lua
IsValidGroupFinderListingTitle(*string* _title_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| title | string | The group title string to validate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| violationCode | NamingError | A violation code indicating if the title is invalid. |

## Example

```lua
local violations = { IsValidGroupFinderListingTitle("My Group") }
