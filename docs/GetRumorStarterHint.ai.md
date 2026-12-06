+++
title = "GetRumorStarterHint"
api_version = "101051"
category = "General"
+++

# GetRumorStarterHint

Returns the hint text for a specific rumor.

## Signature

```lua
GetRumorStarterHint(*integer* _rumorId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The ID of the rumor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| starterHint | string | The hint text for the rumor. |

## Example

```lua
return GetRumorStarterHint(rumorId)
