+++
title = "GetChatterFarewell"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetChatterFarewell

Retrieves the string used to end a conversation and a boolean indicating if the string is important.

## Signature

```lua
GetChatterFarewell()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backToTOCString | string | None |
| farewellString | string | None |
| isImportant | bool | None |

## Example

```lua
local _, farewell = GetChatterFarewell()
if(farewell == "") then farewell = GetString(SI_GOODBYE) end
