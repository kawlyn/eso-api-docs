+++
title = "GetAntiquityZoneId"
api_version = "101051"
category = "General"
+++

# GetAntiquityZoneId

Returns the zone ID for a given antiquity.

## Signature

```lua
GetAntiquityZoneId(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The zone ID of the antiquity. |

## Example

```lua
local zoneId = GetAntiquityZoneId(antiquityId)
