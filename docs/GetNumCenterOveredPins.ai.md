+++
title = "GetNumCenterOveredPins"
api_version = "101051"
category = "General"
+++

# GetNumCenterOveredPins

Returns the number of pins currently centered over the container.

## Signature

```lua
GetNumCenterOveredPins()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCenterOveredPins | integer | The number of pins centered over the container. |

## Example

```lua
for i = 1, self.container:GetNumCenterOveredPins() do
