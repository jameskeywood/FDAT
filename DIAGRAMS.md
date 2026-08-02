# System diagrams

## Current state

```mermaid
flowchart LR
    subgraph Clients
        A[yfinance]
        B[FMP]
		C[NewsAPI]
		D[Finnhub]
    end
	
	E[Scheduler]

    subgraph Ingestion
        F[API gateway]
        G[Normalise to models]
    end
	
	H[(Iceberg warehouse)]

    subgraph Transformation
        I[Create database]
    end
	
	J[(DuckDB database)]

	subgraph User interface
		K[Analyse data]	
	end

    A <--> E
    B <--> E
    C <--> E
    D <--> E
    E --> F
    F --> G
	G --> H
	H --> I
	I --> J
	J --> K
```

## Goal state

```mermaid
flowchart LR
    subgraph History clients
        A[yfinance]
        B[FMP]
		C[NewsAPI]
		D[Finnhub]
		E[GDELT]
    end
	
	F[Scheduler]

    subgraph Ingestion
        G[API gateway]
        H[Normalise to models]
    end
	
	subgraph Live clients
		I[Price]
		J[News]
		K[Event listener]	
	end
	
	L[(Iceberg warehouse)]
	
	subgraph Machine learning
		M[Train on data]
		N[ML model]
	end
	
	subgraph Transactions
		O[Load manual transactions]
		P[Transaction API]
	end
	
	Q[Exchange]

	subgraph User interface
		R[Analyse data]	
	end

    A <--> F
    B <--> F
    C <--> F
    D <--> F
    E <--> F	
    F --> G
	G --> H
	H --> L
	I --> K
	J --> K
	K --> N
	L --> M
	L --> R
	M --> N
	N --> P
	O --> L
	P --> L
	P --> Q
```

