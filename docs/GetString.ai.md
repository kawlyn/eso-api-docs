+++
title = "GetString"
api_version = "101051"
category = "General"
+++

# GetString

Retrieves a localized string based on the provided string ID and context ID.

## Signature

```lua
GetString(*string* _stringVariablePrefix_, *integer* _contextId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| stringVariablePrefix | string | The string ID to look up. |
| contextId | integer | The context ID for the string lookup. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stringValue | string | The localized string corresponding to the provided ID and context. |

## Example

```lua
local header = GetString(SI_TRIBUTE_FINDER_REWARDS_SEASON_TIER_HEADER)
