+++
title = "GetTributeMatchType"
api_version = "101051"
category = "General"
+++

# GetTributeMatchType

Returns the type of the current Tribute match.

## Signature

```lua
GetTributeMatchType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| matchType | TributeMatchType | The type of the current Tribute match. |

## Example

```lua
local matchType = GetTributeMatchType()
local matchTypeString = GetString("SI_TRIBUTEMATCHTYPE", matchType)
