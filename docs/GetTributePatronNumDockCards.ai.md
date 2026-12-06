+++
title = "GetTributePatronNumDockCards"
api_version = "101051"
category = "General"
+++

# GetTributePatronNumDockCards

Returns the number of dock cards associated with a specific patron.

## Signature

```lua
GetTributePatronNumDockCards(*integer* _patronId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numStarterCards | integer | The number of dock cards for the patron. |

## Example

```lua
local patronId = 12345
for i = 1, GetTributePatronNumDockCards(patronId) do
    -- Process dock card
end
