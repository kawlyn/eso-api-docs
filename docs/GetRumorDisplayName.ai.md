+++
title = "GetRumorDisplayName"
api_version = "101051"
category = "General"
+++

# GetRumorDisplayName

Returns the display name of a rumor based on the provided rumor ID.

## Signature

```lua
GetRumorDisplayName(integer rumorId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The ID of the rumor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the rumor. |

## Example

```lua
local rumorName = GetRumorDisplayName(rumorId)
