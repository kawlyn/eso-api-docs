+++
title = "IsRumorNew"
api_version = "101051"
category = "General"
+++

# IsRumorNew

Checks whether a rumor is new based on the provided rumor ID.

## Signature

```lua
IsRumorNew(*integer* _rumorId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The unique identifier of the rumor to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isNew | bool | True if the rumor is new, false otherwise. |

## Example

```lua
local isNew = IsRumorNew(rumorId)
