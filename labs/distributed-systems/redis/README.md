@'
# Redis — Distributed Systems Lab

## Environment
- Redis Server 7.0.15
- Python 3.10
- redis-py 6.4.0
- FastAPI
- Ubuntu 24.04 WSL2
- Windows PowerShell

## Redis Fundamentals
- Redis Strings and Hashes
- Lists, Sets and Sorted Sets
- TTL and key expiration
- Atomic operations: INCR, DECR, SET NX
- Transactions: MULTI, EXEC, DISCARD, WATCH

## Python Integration
- Synchronous and asynchronous Redis concepts
- redis.asyncio
- JSON serialization and deserialization
- Connection pooling
- Connection lifecycle management

## Caching
- Cache-aside pattern
- Cache hits and misses
- Cache invalidation
- TTL-based caching
- Cache stampede and TTL jitter
- Redis failure fallback

## FastAPI Integration
- Application lifespan
- Dependency injection
- GET and PUT endpoints
- Redis health endpoint
- Simulated database repository

## Production Concepts
- RDB and AOF persistence
- Memory management
- Eviction policies: LRU, LFU, noeviction
- Monitoring using INFO and SLOWLOG
- Security: ACL, protected mode and network binding

## Testing
- Pytest asynchronous tests
- Cache hit and miss
- Missing user
- Redis connection failure fallback

## Run Locally

Start Redis in Ubuntu WSL2:

    sudo service redis-server start

Start FastAPI from the redis/src directory:

    uvicorn app.main:app --reload

Open Swagger:

    http://127.0.0.1:8000/docs

Run tests from repository root:

    $env:PYTHONPATH = "labs\distributed-systems\redis\src"
    python -m pytest labs\distributed-systems\redis\tests -v

## Important Architecture Decision

PostgreSQL is intended to remain the persistent source of truth.
Redis is used as an optional caching layer.

The current FastAPI demonstration uses an in-memory simulated database,
not a real PostgreSQL connection.
'@ | Set-Content "labs\distributed-systems\redis\README.md"