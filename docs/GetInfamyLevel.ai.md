+++
title = "GetInfamyLevel"
api_version = "101051"
category = "General"
+++

# GetInfamyLevel

Returns the infamy threshold type for a given amount of infamy.

## Signature

```lua
GetInfamyLevel(infamyAmount)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| infamyAmount | integer | The amount of infamy to evaluate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| infamyLevel | InfamyThresholdsType | The infamy threshold type corresponding to the provided amount. |

## Example

```lua
local infamyLevel = GetInfamyLevel(infamyAmount)
