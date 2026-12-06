+++
title = "GetNextAntiquityId"
api_version = "101051"
category = "General"
+++

# GetNextAntiquityId

Retrieves the next antiquity ID in the sequence. When called without an argument, it returns the first antiquity ID. When called with an ID, it returns the next sequential ID.

## Signature

```lua
GetNextAntiquityId(*integer:nilable* _lastAntiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastAntiquityId | integer:nilable | The ID of the last antiquity retrieved. If nil, returns the first antiquity ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextAntiquityId | integer:nilable | The next antiquity ID in the sequence, or nil if there are no more. |

## Example

```lua
local antiquityId = GetNextAntiquityId()
while antiquityId do
    -- Process antiquityId
    antiquityId = GetNextAntiquityId(antiquityId)
end
